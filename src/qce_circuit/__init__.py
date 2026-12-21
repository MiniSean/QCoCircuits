# Public names of this package, imported on first use (PEP 562), so importing one submodule
# (e.g. the channel identifiers) does not load the whole package (drawing, Stim, ...).
import importlib
from typing import TYPE_CHECKING, Any, Dict, List

if TYPE_CHECKING:  # Static tools (IDEs, type checkers) resolve the public names as before.
    from .language.declarative_circuit import DeclarativeCircuit
    from .language.intrf_declarative_circuit import IDeclarativeCircuit
    from .language.intrf_declarative_circuit import InitialStateEnum
    from .language.intrf_declarative_circuit import InitialStateContainer
    from .structure.intrf_circuit_operation import ICircuitOperation
    from .structure.intrf_circuit_operation import RelationLink
    from .structure.intrf_circuit_operation import RelationType
    from .structure.intrf_circuit_operation import ChannelIdentifier
    from .structure.intrf_circuit_operation import QubitChannel
    from .structure.registry_duration import FixedDurationStrategy
    from .structure.registry_duration import RegistryDurationStrategy
    from .structure.registry_duration import DurationRegistry
    from .structure.registry_repetition import FixedRepetitionStrategy
    from .structure.registry_repetition import RegistryRepetitionStrategy
    from .structure.registry_repetition import RepetitionRegistry
    from .structure.registry_acquisition import RegistryAcquisitionStrategy
    from .structure.registry_acquisition import AcquisitionRegistry
    from .structure.circuit_operations import Reset
    from .structure.circuit_operations import Wait
    from .structure.circuit_operations import Rx180
    from .structure.circuit_operations import Rx90
    from .structure.circuit_operations import Rxm90
    from .structure.circuit_operations import Ry180
    from .structure.circuit_operations import Ry90
    from .structure.circuit_operations import Rym90
    from .structure.circuit_operations import VirtualPhase
    from .structure.circuit_operations import Rphi90
    from .structure.circuit_operations import CPhase
    from .structure.circuit_operations import DispersiveMeasure
    from .structure.circuit_operations import Identity
    from .structure.circuit_operations import Hadamard
    from .structure.circuit_operations import Barrier
    from .library.repetition_code.circuit_components import RepetitionCodeDescription
    from .library.repetition_code.circuit_constructors import construct_repetition_code_circuit
    from .library.repetition_code.circuit_constructors import construct_repetition_code_circuit_simplified
    from .visualization.visualize_circuit.display_circuit import plot_circuit
    from .visualization.visualize_layout.display_connectivity import plot_gate_sequences

_LAZY_NAMES: Dict[str, str] = {
    "DeclarativeCircuit": ".language.declarative_circuit",
    "IDeclarativeCircuit": ".language.intrf_declarative_circuit",
    "InitialStateEnum": ".language.intrf_declarative_circuit",
    "InitialStateContainer": ".language.intrf_declarative_circuit",
    "ICircuitOperation": ".structure.intrf_circuit_operation",
    "RelationLink": ".structure.intrf_circuit_operation",
    "RelationType": ".structure.intrf_circuit_operation",
    "ChannelIdentifier": ".structure.intrf_circuit_operation",
    "QubitChannel": ".structure.intrf_circuit_operation",
    "FixedDurationStrategy": ".structure.registry_duration",
    "RegistryDurationStrategy": ".structure.registry_duration",
    "DurationRegistry": ".structure.registry_duration",
    "FixedRepetitionStrategy": ".structure.registry_repetition",
    "RegistryRepetitionStrategy": ".structure.registry_repetition",
    "RepetitionRegistry": ".structure.registry_repetition",
    "RegistryAcquisitionStrategy": ".structure.registry_acquisition",
    "AcquisitionRegistry": ".structure.registry_acquisition",
    "Reset": ".structure.circuit_operations",
    "Wait": ".structure.circuit_operations",
    "Rx180": ".structure.circuit_operations",
    "Rx90": ".structure.circuit_operations",
    "Rxm90": ".structure.circuit_operations",
    "Ry180": ".structure.circuit_operations",
    "Ry90": ".structure.circuit_operations",
    "Rym90": ".structure.circuit_operations",
    "VirtualPhase": ".structure.circuit_operations",
    "Rphi90": ".structure.circuit_operations",
    "CPhase": ".structure.circuit_operations",
    "DispersiveMeasure": ".structure.circuit_operations",
    "Identity": ".structure.circuit_operations",
    "Hadamard": ".structure.circuit_operations",
    "Barrier": ".structure.circuit_operations",
    "RepetitionCodeDescription": ".library.repetition_code.circuit_components",
    "construct_repetition_code_circuit": ".library.repetition_code.circuit_constructors",
    "construct_repetition_code_circuit_simplified": ".library.repetition_code.circuit_constructors",
    "plot_circuit": ".visualization.visualize_circuit.display_circuit",
    "plot_gate_sequences": ".visualization.visualize_layout.display_connectivity",
}
"""Public name -> module that defines it."""

__all__ = [
    "DeclarativeCircuit",
    "IDeclarativeCircuit",
    "ICircuitOperation",
    "RelationLink",
    "RelationType",
    "ChannelIdentifier",
    "QubitChannel",
    "FixedDurationStrategy",
    "FixedRepetitionStrategy",
    "RegistryDurationStrategy",
    "RegistryRepetitionStrategy",
    "RegistryAcquisitionStrategy",
    "DurationRegistry",
    "RepetitionRegistry",
    "AcquisitionRegistry",
    "Reset",
    "Wait",
    "Rx180",
    "Rx90",
    "Rxm90",
    "Ry180",
    "Ry90",
    "Rym90",
    "VirtualPhase",
    "Rphi90",
    "CPhase",
    "DispersiveMeasure",
    "Identity",
    "Hadamard",
    "Barrier",
    "construct_repetition_code_circuit",
    "construct_repetition_code_circuit_simplified",
    "InitialStateEnum",
    "RepetitionCodeDescription",
    "plot_circuit",
    "plot_gate_sequences",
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
