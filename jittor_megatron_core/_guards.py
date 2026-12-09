"""Small adapter contracts using the pinned frontend's required-callback marker."""
from packaging.version import InvalidVersion, Version


class UnsupportedAdapterVersion(RuntimeError):
    pass


def required_patch(callback):
    callback._jittor_required_patch = True
    return callback


def require_version(library, admitted):
    allowed = tuple(Version(item) for item in admitted)

    def validate(module):
        actual = getattr(module, "__version__", None)
        try:
            parsed = Version(str(actual).split("+", 1)[0])
        except InvalidVersion as exc:
            raise UnsupportedAdapterVersion(f"{library}: missing or invalid version {actual!r}") from exc
        if parsed not in allowed:
            raise UnsupportedAdapterVersion(f"{library}: expected {admitted}, got {actual!r}")
        return False

    return required_patch(validate)
