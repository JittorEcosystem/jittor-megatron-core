"""Compare all finite model trace fields in an independent native Torch process."""
import argparse,json,os
from pathlib import Path
os.environ.pop("JITTOR_TORCH_SHIM",None)
import numpy as np
import torch
assert hasattr(torch,"_C") and not hasattr(torch,"_torch_compat_install_context"),"use independent native Torch"
p=argparse.ArgumentParser();p.add_argument("reference",type=Path);p.add_argument("candidate",type=Path);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
x,y=np.load(a.reference),np.load(a.candidate);assert set(x.files)==set(y.files) and x.files
maximum=0.
for name in x.files:
    assert np.isfinite(x[name]).all() and np.isfinite(y[name]).all(),name
    torch.testing.assert_close(torch.from_numpy(y[name]),torch.from_numpy(x[name]))
    maximum=max(maximum,float(np.max(np.abs(x[name]-y[name]))))
a.output.write_text(json.dumps({"status":"passed","fields":len(x.files),"max_abs":maximum,"criterion":"native torch.testing.assert_close defaults"},indent=2)+"\n")
