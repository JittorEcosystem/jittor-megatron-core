"""Execute original entries or declared model recipes; emit unreviewed evidence."""
import argparse,hashlib,json,os,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def external_output(path):
    path=Path(path).resolve()
    if path==ROOT or ROOT in path.parents:raise ValueError("Evidence, logs and caches must be outside the checkout")
    return path

def main():
    p=argparse.ArgumentParser();p.add_argument("--case",required=True);p.add_argument("--runtime",choices=["jittor","torch"],required=True);p.add_argument("--device",choices=["cuda","npu"],required=True);p.add_argument("--framework-root",type=Path,required=True);p.add_argument("--upstream-root",type=Path,required=True);p.add_argument("--candidate-manifest",type=Path);p.add_argument("--output",type=Path,required=True);a,extra=p.parse_known_args()
    out=external_output(a.output);out.mkdir(parents=True,exist_ok=True)
    catalog=json.loads((ROOT/"support/catalog.json").read_text());tid="U-ALL" if a.case=="unit-tests" else a.case;task=next(t for t in catalog["tasks"] if t["id"]==tid)
    for row in task["source"]:
        source=a.upstream_root/row["path"]
        assert source.is_file() and hashlib.sha256(source.read_bytes()).hexdigest()==row["sha256"],source
    if a.candidate_manifest:
        manifest=json.loads(a.candidate_manifest.read_text())
        for path,h in manifest["files"].items():assert hashlib.sha256((a.framework_root/path).read_bytes()).hexdigest()==h,path
    env=dict(os.environ);env["PYTHONDONTWRITEBYTECODE"]="1";env.setdefault("JITTOR_HOME",str(out/"cache"))
    if a.runtime=="jittor":
        env["JITTOR_TORCH_SHIM"]="1";env["JITTOR_SOURCE_ROOT"]=str(a.framework_root.resolve());env["PYTHONPATH"]=str(a.framework_root/"python")+os.pathsep+env.get("PYTHONPATH","");env["JT_BACKEND_FALLBACK"]="error"
    else:env.pop("JITTOR_TORCH_SHIM",None)
    if task["kind"]=="core_model_contract":
        wanted=2 if tid in {"M004","M005","M006","M007","M008"} else 1
        assert int(env.get("WORLD_SIZE","1"))==wanted,"launch the declared number of ranks"
        probe="mlp.py" if tid=="M001" else "mlp_tanh.py" if tid=="M002" else "gpt_recompute.py" if tid in {"M005","M006","M007","M008"} else "gpt.py"
        modes={"M005":"full_uniform","M006":"full_block","M007":"selective","M008":"saved_shard"}
        if tid in modes:env["MEGATRON_RECOMPUTE"]=modes[tid]
        cmd=[sys.executable,str(ROOT/"tools/execute_entry.py"),a.runtime,str(ROOT/"tools/probes"/probe),"--runtime",a.runtime,"--device",a.device,"--repo",str(a.framework_root),"--upstream",str(a.upstream_root),"--output",str(out)]
    else:
        entry=a.upstream_root/("tests/unit_tests" if tid=="U-ALL" else task["source"][0]["path"])
        cmd=[sys.executable,str(ROOT/"tools/execute_entry.py"),a.runtime,str(entry),*([x for x in extra if x!="--"])]
    with (out/"run.log").open("w") as stream:code=subprocess.run(cmd,env=env,stdout=stream,stderr=subprocess.STDOUT).returncode
    report={"case":tid,"runtime":a.runtime,"device":a.device,"process_exit":code,"status":"execution_completed_not_reviewed" if code==0 else "failed","note":"Review complete task protocol and numeric/device evidence before support import; exit0 alone is not acceptance."}
    (out/"execution.json").write_text(json.dumps(report,indent=2)+"\n");raise SystemExit(code)

if __name__=="__main__":main()
