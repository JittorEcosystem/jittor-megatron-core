"""Activate the chosen frontend before executing an unchanged official entry."""
import os,runpy,sys
from pathlib import Path
mode,entry,*args=sys.argv[1:]
if mode=="jittor":
    os.environ["JITTOR_TORCH_SHIM"]="1"
    from jittor_megatron_core.bootstrap import activate
    activate()
else:os.environ.pop("JITTOR_TORCH_SHIM",None)
entry=Path(entry).resolve();sys.path.insert(0,str(entry.parent));sys.argv=[str(entry),*args]
if entry.is_dir():
    import pytest
    raise SystemExit(pytest.main([str(entry),*args]))
runpy.run_path(str(entry),run_name="__main__")
