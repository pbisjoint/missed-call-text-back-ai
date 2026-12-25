"""Validated fox scene runner. Launch only after static plan and requested-shot checks.

Usage: run_all.py OUT WIDTH HEIGHT SAMPLES [HALF_SHOTS|-] [ONLY_SHOTS]
FOX_SCRIPT: absolute or runner-relative scene script (default shoefox.py)
FOX_PLAN: absolute or scene-relative existing plan JSON. Otherwise infer the
literal plan output path from the scene's 'plan' branch, using its filename
beside the scene to remain portable. Scene must declare literal FPS, END_T,
CUTS and a top-level function for each shot; dynamic contracts fail closed.
PY_BPY: override the bpy interpreter. STEP: positive frame stride.
FOX_CHECK_ONLY=1: validate and print the plan selection; launch nothing.
"""
import ast
import hashlib
import json
import math
import os
from pathlib import Path
import re
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent

class InvalidPlan(ValueError):
    pass


def reject(message):
    raise InvalidPlan(message)


def exact_int(x):
    return type(x) is int


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            reject(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def path_from(value, root):
    p = Path(value).expanduser()
    return (p if p.is_absolute() else root / p).resolve()


def literal_contract(scene):
    if not scene.is_file():
        reject(f"scene not found: {scene}")
    try:
        tree = ast.parse(scene.read_text(encoding="utf-8"), filename=str(scene))
    except (SyntaxError, UnicodeError) as e:
        reject(f"cannot parse scene: {e}")
    literals = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in ("FPS", "END_T", "CUTS"):
                    if target.id in literals:
                        reject(f"multiple assignments to {target.id}; dynamic contract unsupported")
                    try:
                        literals[target.id] = ast.literal_eval(node.value)
                    except (ValueError, TypeError):
                        reject(f"{target.id} must be a literal")
    if set(literals) != {"FPS", "END_T", "CUTS"}:
        reject("scene requires literal FPS, END_T and CUTS")
    fps, end_t, cuts = (literals[x] for x in ("FPS", "END_T", "CUTS"))
    if not exact_int(fps) or fps <= 0:
        reject("FPS must be a positive integer")
    def time_ok(v):
        return type(v) in (int, float) and math.isfinite(v)
    if not time_ok(end_t) or end_t <= 0:
        reject("END_T must be positive and finite")
    if not isinstance(cuts, (list, tuple)) or not cuts:
        reject("CUTS must be a nonempty list")
    declared = {n.name for n in tree.body if isinstance(n, ast.FunctionDef)}
    order, starts = [], []
    for item in cuts:
        if not isinstance(item, (list, tuple)) or len(item) != 2:
            reject("each CUTS item must be a pair")
        name, t = item
        if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name):
            reject("invalid scene shot identifier")
        if name in order or name not in declared:
            reject(f"duplicate or missing scene shot function: {name}")
        if not time_ok(t) or t < 0 or t >= end_t:
            reject(f"invalid cut time for {name}")
        if starts and t <= starts[-1]:
            reject("CUTS must increase strictly")
        order.append(name)
        starts.append(t)
    if starts[0] != 0:
        reject("first cut must start at zero")
    # Both original fox films use F0(t) = int(round(t * FPS)) + 1.
    n = round(end_t * fps)
    f = [round(t * fps) + 1 for t in starts] + [n + 1]
    if n <= 0 or any(a >= b for a,b in zip(f, f[1:])):
        reject("scene has zero-length or overlapping frame ranges")
    expected = {"order": order, "shots": {name: [f[i], f[i+1]-1] for i,name in enumerate(order)}, "N": n}
    # Recognize the explicit literal JSON output inside a plan branch without executing the scene.
    plan_outputs = set()
    for node in ast.walk(tree):
        if not isinstance(node, ast.If):
            continue
        test = node.test
        if not (isinstance(test, ast.Compare) and len(test.ops)==1 and isinstance(test.ops[0],ast.Eq)
                and any(isinstance(c,ast.Constant) and c.value=="plan" for c in test.comparators)
                and isinstance(test.left, ast.Subscript) and isinstance(test.left.value,ast.Attribute)
                and isinstance(test.left.value.value,ast.Name) and test.left.value.value.id=="sys"
                and test.left.value.attr=="argv" and isinstance(test.left.slice,ast.Constant)
                and test.left.slice.value==1):
            continue
        for stmt in node.body:
            for call in ast.walk(stmt):
                if (isinstance(call,ast.Call) and isinstance(call.func,ast.Attribute)
                        and isinstance(call.func.value,ast.Name) and call.func.value.id=="json"
                        and call.func.attr=="dump" and len(call.args)>=2):
                    filearg=call.args[1]
                    if (isinstance(filearg,ast.Call) and isinstance(filearg.func,ast.Name)
                            and filearg.func.id=="open" and filearg.args
                            and isinstance(filearg.args[0],ast.Constant)
                            and isinstance(filearg.args[0].value,str)):
                        plan_outputs.add(Path(filearg.args[0].value.replace("\\","/")).name)
    return expected, plan_outputs


def validate_plan(scene, explicit=None):
    expected, outputs = literal_contract(scene)
    if explicit:
        plan = path_from(explicit, scene.parent)
    else:
        if len(outputs) != 1:
            reject("cannot infer one literal plan output; set FOX_PLAN explicitly")
        plan = scene.parent / next(iter(outputs))
    if not plan.is_file():
        reject(f"scene plan missing: {plan}; generate its plan first or set FOX_PLAN")
    try:
        data = json.loads(plan.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    except (json.JSONDecodeError, UnicodeError) as e:
        reject(f"invalid plan JSON: {e}")
    if not isinstance(data, dict) or not {"order", "shots", "N"} <= set(data):
        reject("plan requires order, shots and N")
    order, shots, n = data["order"], data["shots"], data["N"]
    if (not isinstance(order,list) or not all(isinstance(s,str) for s in order) or len(set(order)) != len(order)
            or not isinstance(shots,dict) or set(shots)!=set(order) or not exact_int(n) or n<=0):
        reject("invalid plan order, shots, or frame count")
    cursor=1
    for name in order:
        pair=shots[name]
        if (not isinstance(pair,list) or len(pair)!=2 or not all(exact_int(v) for v in pair)
                or pair[0]!=cursor or pair[1]<pair[0]):
            reject(f"non-contiguous/non-integer frame range for {name}")
        cursor=pair[1]+1
    if cursor!=n+1:
        reject("plan frame coverage does not match N")
    if {k:data[k] for k in expected} != expected:
        reject(f"plan does not match scene CUTS/FPS/END_T: expected {len(expected['order'])} shots, {expected['N']} frames; got {len(order)} shots, {n} frames")
    return plan, expected


def shot_list(value, order):
    if value in (None, "-"):
        return []
    result=value.split(",")
    if len(set(result)) != len(result) or any(n not in order for n in result):
        reject(f"unknown/duplicate requested shots: {value}")
    return result


def main():
    if not 5 <= len(sys.argv) <= 7:
        reject(__doc__)
    out=Path(sys.argv[1]).resolve()
    try:
        width,height,samples = [int(v) for v in sys.argv[2:5]]
        step=int(os.environ.get("STEP","1"))
    except ValueError:
        reject("dimensions, samples and STEP must be positive integers")
    if min(width,height,samples,step)<=0:
        reject("dimensions, samples and STEP must be positive integers")
    scene=path_from(os.environ.get("FOX_SCRIPT","shoefox.py"),ROOT)
    plan,P=validate_plan(scene,os.environ.get("FOX_PLAN"))
    half=shot_list(sys.argv[5] if len(sys.argv)>5 else None,P["order"])
    only=shot_list(sys.argv[6] if len(sys.argv)>6 else None,P["order"])
    print(f"PLAN PASS: {scene.name} -> {plan.name}; {len(P['order'])} shots, {P['N']} frames; STEP={step}",flush=True)
    if os.environ.get("FOX_CHECK_ONLY")=="1":
        return 0
    bpy_base=ROOT.parent / "shorts_export" / "venv" / ("Scripts/python.exe" if os.name=="nt" else "bin/python")
    bpy=Path(os.environ.get("PY_BPY",str(bpy_base))).expanduser().resolve()
    if not bpy.is_file():
        reject(f"bpy interpreter missing: {bpy}")
    # Bind a resumable output to the precise scene/plan/config; never reuse unverified old frames.
    identity={"scene_sha256":hashlib.sha256(scene.read_bytes()).hexdigest(),
              "plan_sha256":hashlib.sha256(plan.read_bytes()).hexdigest(),
              "size":[width,height],"samples":samples,"step":step}
    receipt=out/"FOX_RENDER_RECEIPT.json"
    if out.exists():
        if not out.is_dir():
            reject("output is not a directory")
        if receipt.exists():
            if json.loads(receipt.read_text(encoding="utf-8")) != identity:
                reject("output receipt does not match scene, plan and render settings; use fresh output")
        elif any(out.iterdir()):
            reject("unverified existing output; use fresh output")
    out.mkdir(parents=True,exist_ok=True)
    if not receipt.exists():
        with receipt.open("x",encoding="utf-8") as f:
            json.dump(identity,f,sort_keys=True)
    t0=time.time()
    BAD=[]
    def miss(n,h):
        a,b=P["shots"][n]
        return [f for f in range(a,b+1,step) if not (out/f"{'h' if h else 'f'}_{f:04d}.jpg").is_file()]
    with open(str(out)+".log","a",buffering=1,encoding="utf-8") as log,open(str(out)+".blend.log","a",encoding="utf-8") as render_log:
        for h,L in ((False,only or P["order"]),(True,half)):
            for n in L:
                for k in range(60):
                    m=miss(n,h)
                    if not m:break
                    r=subprocess.run([str(bpy),"-I",str(scene),"anim",str(out),str(width),str(height),str(samples),n],
                        env=dict(os.environ,HALF="1" if h else "0"),stdout=render_log,stderr=subprocess.STDOUT)
                    remainder=miss(n,h)
                    log.write(f"{n} half={h} try{k} rc={r.returncode} left={len(remainder)} t={time.time()-t0:.0f}\n")
                    if r.returncode!=0 or (len(remainder)==len(m) and k>8):
                        log.write("STUCK "+n+"\n");BAD.append(n);break
                # exhaustion with incomplete frames is also a real failure.
                if miss(n,h) and n not in BAD:
                    BAD.append(n)
        log.write(("FAILED "+",".join(BAD) if BAD else "ALLDONE")+"\n")
    return 1 if BAD else 0


if __name__=="__main__":
    try:
        sys.exit(main())
    except (InvalidPlan,OSError,ValueError) as e:
        print(f"PLAN/RENDER STOP: {e}",file=sys.stderr)
        sys.exit(1)
