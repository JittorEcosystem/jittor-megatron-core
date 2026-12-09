"""Explicit activation; importing this module activates nothing."""
import os
import sys


def activate():
    existing = sys.modules.get("torch")
    if existing is not None and not hasattr(existing, "_torch_compat_install_context"):
        raise RuntimeError("Activate Jittor before importing native Torch")
    os.environ["JITTOR_TORCH_SHIM"] = "1"
    import jittor
    from jittor.compat.shim.runtime import activate as activate_frontend
    from jittor.compat.module_patcher import install_module_patches
    activate_frontend(verbose=False)
    report = install_module_patches(
        entry_point_names=("jittor_megatron_core",),
        expected_entry_points=("jittor_megatron_core",),
    )
    loaded = any(item.kind == "entry_point" and item.name == "jittor_megatron_core"
                 and item.status in ("loaded", "already_loaded") for item in report.results)
    if not loaded or not report.ok:
        raise RuntimeError("The installed Megatron integration entry point did not load successfully")
    return report
