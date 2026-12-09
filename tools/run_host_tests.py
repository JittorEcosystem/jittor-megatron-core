"""Run adapter contracts without importing a numerical runtime."""
import argparse,importlib.metadata,os,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def main():
    p=argparse.ArgumentParser();p.add_argument("--compat-source",type=Path);a=p.parse_args()
    source=a.compat_source or os.environ.get("JITTOR_COMPAT_SOURCE")
    if not source:
        source=Path(importlib.metadata.distribution("jittor-compat").locate_file("jittor/compat"))
    source=Path(source).resolve()
    if not (source/"module_patcher.py").is_file():raise SystemExit("Provide the pinned pure compatibility source with --compat-source")
    os.environ["JITTOR_COMPAT_SOURCE"]=str(source)
    sys.path.insert(0,str(ROOT))
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.discover(str(ROOT/"tests")))
    raise SystemExit(0 if result.wasSuccessful() else 1)

if __name__=="__main__":main()
