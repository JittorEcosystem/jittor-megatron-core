"""Megatron-specific import guard; no tensor or optimizer implementation."""
from ._guards import require_version, required_patch
import sys

SUPPORTED_VERSIONS = ("0.12.1",)
FRAMEWORK_VERSION = "2.0.2"
FRAMEWORK_COMMIT = "b5e88da1d1f664c714e2feb7924cae15ad402ddb"
UPSTREAM_COMMIT = "a845aa7e12b3a117e24c2352b9e3e60bad2e3a17"
_check_core = require_version("megatron-core", SUPPORTED_VERSIONS)
_check_framework = require_version("jittor", (FRAMEWORK_VERSION,))


@required_patch
def _guard_core(module):
    _check_core(module)
    _check_framework(sys.modules.get("jittor"))
    return False


def register(register_module_patch):
    register_module_patch("megatron.core", _guard_core)
