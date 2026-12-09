"""Check exact version/entry-point metadata and wheel/sdist boundaries."""
import argparse,json,tarfile,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def check(directory):
    directory=Path(directory);wheels=list(directory.glob("*.whl"));sdists=list(directory.glob("*.tar.gz"));assert len(wheels)==len(sdists)==1
    with zipfile.ZipFile(wheels[0]) as z:
        files=[n for n in z.namelist() if not n.endswith("/")]
        assert all(n.startswith("jittor_megatron_core/") or ".dist-info/" in n for n in files)
        assert all(n.endswith(".py") for n in files if n.startswith("jittor_megatron_core/"))
        ep=z.read(next(n for n in files if n.endswith("entry_points.txt"))).decode()
        assert "jittor.module_patches" in ep and "jittor_megatron_core:register" in ep
        meta=z.read(next(n for n in files if n.endswith("/METADATA"))).decode()
        c=json.loads((ROOT/"compatibility.json").read_text())
        assert c["version"] in meta and c["framework_source"]["commit"] in meta
    with tarfile.open(sdists[0]) as tar:
        names={"/".join(n.split("/")[1:]) for n in tar.getnames()}
        for p in ROOT.rglob("*"):
            rel=p.relative_to(ROOT)
            if not p.is_file() or any(part in {".git","__pycache__","build","dist"} or part.endswith(".egg-info") for part in rel.parts):continue
            if rel.as_posix()==".gitignore":continue
            assert rel.as_posix() in names,rel
    return {"wheel":wheels[0].name,"sdist":sdists[0].name}

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("artifacts",type=Path);a=p.parse_args();print(check(a.artifacts))
