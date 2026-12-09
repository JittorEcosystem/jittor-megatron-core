"""Verify unmodified upstream bytes and exact source identities."""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def check():
    lock=json.loads((ROOT/"upstream/lock.json").read_text())
    assert lock["commit"]==json.loads((ROOT/"compatibility.json").read_text())["upstream"]["source_commit"]
    for path,expected in lock["files"].items():
        assert hashlib.sha256((ROOT/"upstream"/path).read_bytes()).hexdigest()==expected,path
    actual={p.relative_to(ROOT/"upstream").as_posix() for p in (ROOT/"upstream").rglob("*") if p.is_file() and p.name not in {"lock.json","catalog.json"}}
    assert actual==set(lock["files"])
    return len(actual)

if __name__=="__main__":print("upstream snapshots:",check(),"verified")
