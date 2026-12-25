"""Compile the local import closure in dependency order."""
from pathlib import Path
import os, re, subprocess, sys

root = Path(__file__).resolve().parent
out = root / "build"
out.mkdir(exist_ok=True)
src = {p.stem:p for p in (root / "formal").rglob("*.lean")}
files = {}
def visit(key):
    if key in files:
        return
    p = src[key]
    for dep in re.findall(r"^import\s+([A-Za-z0-9_]+)",p.read_text(encoding="utf8"),re.M):
        if dep in src:
            visit(dep)
    files[key] = p

visit("RawCommand")
if "--list" in sys.argv:
    print(len(files), "modules")
    sys.exit(0)
env = os.environ.copy()
env["LEAN_PATH"] = os.pathsep.join(filter(None,[str(out),env.get("LEAN_PATH")]))
for name,p in files.items():
    print(name,flush=True)
    subprocess.run(["lean","-j","1","-o",str(out/(name+".olean")),p.name],
                   cwd=p.parent,env=env,check=True)
