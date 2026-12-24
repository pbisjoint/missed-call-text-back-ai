#!/usr/bin/env python3
"""Fetches the free software graphics driver (Mesa, MIT licence) from Debian 12 and unpacks it into one folder. No administrator, nothing gets installed.
  python make_mesa.py <folder>      needs: tar with xz, about 250 MB on disk. Every package is checked against Debian's SHA-256."""
import hashlib, io, lzma, pathlib, re, shutil, subprocess, sys, tarfile, urllib.request
B = "https://deb.debian.org/debian/"
WANT = "libegl-mesa0 libgl1-mesa-dri libglx-mesa0 libglapi-mesa libgbm1 libegl1 libgl1 libglx0 libopengl0 libglvnd0 libllvm15 libdrm2 libdrm-amdgpu1 libdrm-intel1 libdrm-nouveau2 libdrm-radeon1 libpciaccess0 libelf1 libz3-4 libxml2 libicu72 libedit2 libtinfo6 libbsd0 libmd0 libsensors5 libx11-6 libx11-xcb1 libxcb1 libxcb-dri2-0 libxcb-dri3-0 libxcb-present0 libxcb-randr0 libxcb-sync1 libxcb-xfixes0 libxcb-shm0 libxcb-glx0 libxau6 libxdmcp6 libxext6 libxfixes3 libxxf86vm1 libxshmfence1 libwayland-client0 libwayland-server0 libexpat1 libffi8 libzstd1 liblzma5 zlib1g".split()
def main(out):
    out = pathlib.Path(out).resolve(); lib = out / "lib"; lib.mkdir(parents=True, exist_ok=True); g = lambda u: urllib.request.urlopen(u, timeout=120).read()
    P = {}
    ix = g(B + "dists/bookworm/main/binary-amd64/Packages.xz"); rel = g(B + "dists/bookworm/InRelease")        # the signed release file names the hash of the index
    if hashlib.sha256(ix).hexdigest() + " " not in rel.decode() or "main/binary-amd64/Packages.xz" not in rel.decode(): sys.exit("the package index does not fit Debian's release file")
    if shutil.which("gpgv") and pathlib.Path("/usr/share/keyrings/debian-archive-keyring.gpg").is_file():
        (out / "InRelease").write_bytes(rel); subprocess.run(["gpgv", "--keyring", "/usr/share/keyrings/debian-archive-keyring.gpg", str(out / "InRelease")], check=True)
    else: print("signature not checked (no gpgv or Debian keys here), hashes and https are checked")
    for s in lzma.decompress(ix).decode().split("\n\n"):
        d = dict(re.findall(r"^(Package|Filename|SHA256): (.*)$", s, re.M))
        if d.get("Package") in WANT: P[d["Package"]] = d
    miss = [w for w in WANT if w not in P]; print("missing packages:", miss or "none")
    for w, d in P.items():
        b = g(B + d["Filename"])
        if hashlib.sha256(b).hexdigest() != d["SHA256"]: sys.exit("wrong hash " + w)
        i = 8; data = None                                             # a .deb is an "ar" archive
        while i < len(b):
            n, z = b[i:i + 16].decode().strip().rstrip("/"), int(b[i + 48:i + 58]); 
            if n.startswith("data.tar"): data = b[i + 60:i + 60 + z]
            i += 60 + z + z % 2
        with tarfile.open(fileobj=io.BytesIO(data)) as t:
            for m in t.getmembers():
                p = pathlib.PurePosixPath(m.name); so = ".so" in p.name
                if not so or not (m.isfile() or m.issym() or m.islnk()) or ("dri" in p.parts and p.name not in ("swrast_dri.so", "kms_swrast_dri.so")): continue
                q = (out / "dri" if "dri" in p.parts else lib) / p.name; q.parent.mkdir(exist_ok=True)
                if q.exists() or q.is_symlink(): q.unlink()
                if m.issym(): q.symlink_to(pathlib.PurePosixPath(m.linkname).name)
                else: q.write_bytes(t.extractfile(m).read())
        print("  ", w)
    if not (out / "dri/swrast_dri.so").is_file(): sys.exit("the software driver is missing")
    (out / "50_mesa.json").write_text('{"file_format_version":"1.0.0","ICD":{"library_path":"%s"}}' % (lib / "libEGL_mesa.so.0"))
    print("DONE", out)
main(sys.argv[1])
