"""Clean cheap (2-3 sample) renders with their neighbours, ONE SHOT per folder (never mix shots):
   python smooth.py rough_shot_folder clean_shot_folder
Each picture is averaged with the one before and after, moved along the motion, only where they agree."""
import sys, os, glob, cv2, numpy as np
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); dis.setFinestScale(0)
def warp(N, C):
    f = dis.calc(cv2.cvtColor(C, cv2.COLOR_BGR2GRAY), cv2.cvtColor(N, cv2.COLOR_BGR2GRAY), None); h, w = f.shape[:2]
    X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    return cv2.remap(N, X + f[..., 0], Y + f[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def smooth(C, others):
    c = C.astype(np.float32); acc = c.copy(); W = np.ones(c.shape[:2], np.float32)
    for N in others:
        n = warp(N, C).astype(np.float32); d = cv2.GaussianBlur(np.abs(n - c).max(axis=2), (0, 0), 1.2); w = np.clip((18 - d) / 10, 0, 1)
        acc += n * w[..., None]; W += w
    return np.clip(acc / W[..., None] + .5, 0, 255).astype(np.uint8)
if __name__ == "__main__":
    src, out = sys.argv[1:3]; assert os.path.abspath(src) != os.path.abspath(out), "use a new folder"; os.makedirs(out, exist_ok=True)
    files = sorted(glob.glob(os.path.join(src, "*.png")) + glob.glob(os.path.join(src, "*.jpg"))); F = [cv2.imread(p) for p in files]
    for i, p in enumerate(files):
        a = smooth(F[i], [F[k] for k in (i - 1, i + 1) if 0 <= k < len(F)])
        if a.shape[1] != 540:  # rendered small: scale up and sharpen a little
            a = cv2.resize(a, (540, 960), interpolation=cv2.INTER_LANCZOS4); a = cv2.addWeighted(a, 1.35, cv2.GaussianBlur(a, (0, 0), 1.0), -.35, 0)
        cv2.imwrite(os.path.join(out, os.path.basename(p)), a)
    print("smoothed", len(files), "pictures into", out)
