# -------------------------------------------
# Compatibility helper for the deprecated optional OpenQL dependency.
# -------------------------------------------
import warnings
from types import ModuleType

DEPRECATION_MESSAGE: str = (
    "qce_circuit.addon_openql is deprecated and scheduled for removal in a future release. "
    "The 'qutechopenql' dependency is now an optional extra (Python < 3.13): "
    "install it with `pip install \"qcecircuits[openql]\"`."
)

MISSING_DEPENDENCY_MESSAGE: str = (
    "Optional dependency 'qutechopenql' is required to use qce_circuit.addon_openql. "
    "Note that qce_circuit.addon_openql is deprecated and scheduled for removal. "
    "On Python < 3.13, install it with `pip install \"qcecircuits[openql]\"`."
)


def import_openql() -> ModuleType:
    """Emit a deprecation warning and import ``openql``, raising a clear ImportError if absent."""
    warnings.warn(DEPRECATION_MESSAGE, DeprecationWarning, stacklevel=2)
    try:
        import openql as _openql
    except ModuleNotFoundError as exc:
        raise ImportError(MISSING_DEPENDENCY_MESSAGE) from exc
    return _openql


ql: ModuleType = import_openql()
