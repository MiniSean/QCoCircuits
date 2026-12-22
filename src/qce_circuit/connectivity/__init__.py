# Public names of this package, imported on first use (PEP 562), so importing one submodule
# (e.g. the channel identifiers) does not load the whole package (drawing, Stim, ...).
import importlib
from typing import TYPE_CHECKING, Any, Dict, List

if TYPE_CHECKING:  # Static tools (IDEs, type checkers) resolve the public names as before.
    from .intrf_connectivity import IConnectivityLayer
    from .intrf_connectivity_gate_sequence import IGateSequenceLayer
    from .intrf_connectivity_gate_sequence import GateSequenceLayer
    from .intrf_connectivity_gate_sequence import OperationType
    from .intrf_connectivity_gate_sequence import Operation
    from .intrf_channel_identifier import IQubitID
    from .intrf_channel_identifier import IEdgeID
    from .intrf_channel_identifier import QubitIDObj
    from .intrf_channel_identifier import EdgeIDObj

_LAZY_NAMES: Dict[str, str] = {
    "IConnectivityLayer": ".intrf_connectivity",
    "IGateSequenceLayer": ".intrf_connectivity_gate_sequence",
    "GateSequenceLayer": ".intrf_connectivity_gate_sequence",
    "OperationType": ".intrf_connectivity_gate_sequence",
    "Operation": ".intrf_connectivity_gate_sequence",
    "IQubitID": ".intrf_channel_identifier",
    "IEdgeID": ".intrf_channel_identifier",
    "QubitIDObj": ".intrf_channel_identifier",
    "EdgeIDObj": ".intrf_channel_identifier",
}
"""Public name -> module that defines it."""

__all__ = [
    "IConnectivityLayer",
    "IGateSequenceLayer",
    "GateSequenceLayer",
    "OperationType",
    "Operation",
    "IQubitID",
    "IEdgeID",
    "QubitIDObj",
    "EdgeIDObj",
]


def __getattr__(name: str) -> Any:
    """
    :param name: Attribute looked up on the package.
    :return: Public name, imported from its module on first use. Any other name (a submodule reached as an attribute,
        e.g. qce_circuit.structure.circuit_operations) first imports every public name, as the former eager
        __init__ did, so attribute chains through submodules keep working.
    :raises AttributeError: When the package has no such attribute.
    """
    if name in _LAZY_NAMES:
        value = getattr(importlib.import_module(_LAZY_NAMES[name], __name__), name)
        globals()[name] = value
        return value
    for module in dict.fromkeys(_LAZY_NAMES.values()):
        importlib.import_module(module, __name__)
    if name in globals():
        return globals()[name]
    try:
        return importlib.import_module(f".{name}", __name__)
    except ModuleNotFoundError as exception:
        if exception.name != f"{__name__}.{name}":
            raise
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}") from None


def __dir__() -> List[str]:
    """:return: Module attributes, including the not yet imported public names."""
    return sorted(set(globals()) | set(_LAZY_NAMES))
