# -------------------------------------------
# Module containing surface-code connectivity.
# -------------------------------------------
from qce_circuit.utilities.singleton_base import SingletonABCMeta
from qce_circuit.connectivity.intrf_channel_identifier import (
    QubitIDObj,
    EdgeIDObj,
)
from qce_circuit.connectivity.connectivity_surface_code import (
    ParityGroup,
    StabilizerType,
    SurfaceTuna17Layer,
)
from qce_circuit.connectivity.generic_gate_sequence import (
    IGenericSurfaceCodeLayer,
    GenericSurfaceCode,
    LogicalObservable,
)
from qce_circuit.connectivity.intrf_connectivity_gate_sequence import (
    GateSequenceLayer,
    Operation,
)


class Surface13ARound4Code(GenericSurfaceCode, IGenericSurfaceCodeLayer, metaclass=SingletonABCMeta):

    # region Class Constructor
    def __init__(self):
        super().__init__(
            gate_sequences=[
                GateSequenceLayer(
                    _park_operations=[
                        Operation.type_park(QubitIDObj('D8')),
                        Operation.type_park(QubitIDObj('X3')),
                        Operation.type_park(QubitIDObj('X2')),
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z3'), QubitIDObj('D7'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('D5'), QubitIDObj('Z1'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D9'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                        Operation.type_park(QubitIDObj('X3')),
                        Operation.type_park(QubitIDObj('X2')),
                        Operation.type_park(QubitIDObj('D1')),
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('D4'), QubitIDObj('Z3'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('D6'), QubitIDObj('Z4'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D2'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                        Operation.type_park(QubitIDObj('Z3')),
                        Operation.type_park(QubitIDObj('X3')),
                        Operation.type_park(QubitIDObj('D9')),
                        Operation.type_park(QubitIDObj('X2')),
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('D4'), QubitIDObj('Z1'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D8'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('D6'), QubitIDObj('Z2'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                        Operation.type_park(QubitIDObj('X3')),
                        Operation.type_park(QubitIDObj('X2')),
                        Operation.type_park(QubitIDObj('D2')),
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('D5'), QubitIDObj('Z4'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D1'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z2'), QubitIDObj('D3'))),
                    ],
                ),
            ],
            parity_group_z=[
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z1'),
                    _data_qubits=[QubitIDObj('D1'), QubitIDObj('D2'), QubitIDObj('D4'), QubitIDObj('D5')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z2'),
                    _data_qubits=[QubitIDObj('D3'), QubitIDObj('D6')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z3'),
                    _data_qubits=[QubitIDObj('D4'), QubitIDObj('D7')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z4'),
                    _data_qubits=[QubitIDObj('D5'), QubitIDObj('D6'), QubitIDObj('D8'), QubitIDObj('D9')]
                ),
            ],
            parity_group_x=[],
        )
    # endregion


class Surface13BRound4Code(GenericSurfaceCode, IGenericSurfaceCodeLayer, metaclass=SingletonABCMeta):

    # region Class Constructor
    def __init__(self):
        super().__init__(
            gate_sequences=[
                GateSequenceLayer(
                    _park_operations=[
                        Operation.type_park(QubitIDObj('D8')),
                        Operation.type_park(QubitIDObj('Z4')),
                        Operation.type_park(QubitIDObj('D1')),
                        Operation.type_park(QubitIDObj('Z2')),
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D8'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('D6'), QubitIDObj('X2'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X1'), QubitIDObj('D2'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                        Operation.type_park(QubitIDObj('D8')),
                        Operation.type_park(QubitIDObj('Z4')),
                        Operation.type_park(QubitIDObj('Z1')),
                        Operation.type_park(QubitIDObj('D2')),
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D7'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('D5'), QubitIDObj('X2'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X1'), QubitIDObj('D1'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                        Operation.type_park(QubitIDObj('D8')),
                        Operation.type_park(QubitIDObj('Z4')),
                        Operation.type_park(QubitIDObj('Z1')),
                        Operation.type_park(QubitIDObj('D2')),
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X4'), QubitIDObj('D9'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('D5'), QubitIDObj('X3'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D3'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                        Operation.type_park(QubitIDObj('Z3')),
                        Operation.type_park(QubitIDObj('D9')),
                        Operation.type_park(QubitIDObj('Z1')),
                        Operation.type_park(QubitIDObj('D3')),
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('D4'), QubitIDObj('X3'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X4'), QubitIDObj('D8'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D2'))),
                    ],
                ),
            ],
            parity_group_z=[
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('X1'),
                    _data_qubits=[QubitIDObj('D1'), QubitIDObj('D2')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('X2'),
                    _data_qubits=[QubitIDObj('D2'), QubitIDObj('D3'), QubitIDObj('D5'), QubitIDObj('D6')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('X3'),
                    _data_qubits=[QubitIDObj('D4'), QubitIDObj('D5'), QubitIDObj('D7'), QubitIDObj('D8')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('X4'),
                    _data_qubits=[QubitIDObj('D8'), QubitIDObj('D9')]
                ),
            ],
            parity_group_x=[],
        )
    # endregion


class Surface17Round8Code(GenericSurfaceCode, IGenericSurfaceCodeLayer, metaclass=SingletonABCMeta):

    # region Class Constructor
    def __init__(self):
        super().__init__(
            gate_sequences=[
                GateSequenceLayer(
                    _park_operations=[
                        Operation.type_park(QubitIDObj('D8')),
                        Operation.type_park(QubitIDObj('Z4')),
                        Operation.type_park(QubitIDObj('D1')),
                        Operation.type_park(QubitIDObj('Z2')),
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D8'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('D6'), QubitIDObj('X2'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X1'), QubitIDObj('D2'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                        Operation.type_park(QubitIDObj('D8')),
                        Operation.type_park(QubitIDObj('Z4')),
                        Operation.type_park(QubitIDObj('Z1')),
                        Operation.type_park(QubitIDObj('D2')),
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D7'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('D5'), QubitIDObj('X2'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X1'), QubitIDObj('D1'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                        Operation.type_park(QubitIDObj('D8')),
                        Operation.type_park(QubitIDObj('Z4')),
                        Operation.type_park(QubitIDObj('Z1')),
                        Operation.type_park(QubitIDObj('D2')),
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X4'), QubitIDObj('D9'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('D5'), QubitIDObj('X3'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D3'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                        Operation.type_park(QubitIDObj('Z3')),
                        Operation.type_park(QubitIDObj('D9')),
                        Operation.type_park(QubitIDObj('Z1')),
                        Operation.type_park(QubitIDObj('D3')),
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('D4'), QubitIDObj('X3'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X4'), QubitIDObj('D8'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D2'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                        Operation.type_park(QubitIDObj('D8')),
                        Operation.type_park(QubitIDObj('X3')),
                        Operation.type_park(QubitIDObj('X2')),
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z3'), QubitIDObj('D7'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('D5'), QubitIDObj('Z1'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D9'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                        Operation.type_park(QubitIDObj('X3')),
                        Operation.type_park(QubitIDObj('X2')),
                        Operation.type_park(QubitIDObj('D1')),
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('D4'), QubitIDObj('Z3'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('D6'), QubitIDObj('Z4'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D2'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                        Operation.type_park(QubitIDObj('Z3')),
                        Operation.type_park(QubitIDObj('X3')),
                        Operation.type_park(QubitIDObj('D9')),
                        Operation.type_park(QubitIDObj('X2')),
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('D4'), QubitIDObj('Z1'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D8'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('D6'), QubitIDObj('Z2'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                        Operation.type_park(QubitIDObj('X3')),
                        Operation.type_park(QubitIDObj('X2')),
                        Operation.type_park(QubitIDObj('D2')),
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('D5'), QubitIDObj('Z4'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D1'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z2'), QubitIDObj('D3'))),
                    ],
                ),
            ],
            parity_group_z=[
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z1'),
                    _data_qubits=[QubitIDObj('D1'), QubitIDObj('D2'), QubitIDObj('D4'), QubitIDObj('D5')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z2'),
                    _data_qubits=[QubitIDObj('D3'), QubitIDObj('D6')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z3'),
                    _data_qubits=[QubitIDObj('D4'), QubitIDObj('D7')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z4'),
                    _data_qubits=[QubitIDObj('D5'), QubitIDObj('D6'), QubitIDObj('D8'), QubitIDObj('D9')]
                ),
            ],
            parity_group_x=[
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X1'),
                    _data_qubits=[QubitIDObj('D1'), QubitIDObj('D2')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X2'),
                    _data_qubits=[QubitIDObj('D2'), QubitIDObj('D3'), QubitIDObj('D5'), QubitIDObj('D6')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X3'),
                    _data_qubits=[QubitIDObj('D4'), QubitIDObj('D5'), QubitIDObj('D7'), QubitIDObj('D8')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X4'),
                    _data_qubits=[QubitIDObj('D8'), QubitIDObj('D9')]
                ),
            ],
            logical_observables=[
                LogicalObservable(
                    observable_basis=StabilizerType.STABILIZER_X,
                    data_qubit_projections={
                        QubitIDObj("D1"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D4"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D7"): StabilizerType.STABILIZER_X,
                    },
                    supporting_stabilizers=[
                        QubitIDObj("X1"),
                        QubitIDObj("X2"),
                        QubitIDObj("X3"),
                        QubitIDObj("X4"),
                    ],
                    default_projections=StabilizerType.STABILIZER_X
                ),
                LogicalObservable(
                    observable_basis=StabilizerType.STABILIZER_Y,
                    data_qubit_projections={
                        QubitIDObj("D1"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D4"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D7"): StabilizerType.STABILIZER_Y,
                        QubitIDObj("D8"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D9"): StabilizerType.STABILIZER_Z,
                    },
                    supporting_stabilizers=[
                        QubitIDObj("Z4"),
                        QubitIDObj("Z2"),
                    ],
                    default_projections=StabilizerType.STABILIZER_Z
                ),
                LogicalObservable(
                    observable_basis=StabilizerType.STABILIZER_Z,
                    data_qubit_projections={
                        QubitIDObj("D7"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D8"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D9"): StabilizerType.STABILIZER_Z,
                    },
                    supporting_stabilizers=[
                        QubitIDObj("Z1"),
                        QubitIDObj("Z2"),
                        QubitIDObj("Z3"),
                        QubitIDObj("Z4"),
                    ],
                    default_projections=StabilizerType.STABILIZER_Z
                )
            ],
        )
    # endregion


class Surface17Round4Code(GenericSurfaceCode, IGenericSurfaceCodeLayer, metaclass=SingletonABCMeta):

    # region Class Constructor
    def __init__(self):
        super().__init__(
            gate_sequences=[
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D7'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D8'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D4'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X1'), QubitIDObj('D1'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z2'), QubitIDObj('D6'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D8'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D1'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D6'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X1'), QubitIDObj('D2'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z2'), QubitIDObj('D3'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D4'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D9'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D2'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z3'), QubitIDObj('D7'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X4'), QubitIDObj('D8'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D6'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D2'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D3'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z3'), QubitIDObj('D4'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X4'), QubitIDObj('D9'))),
                    ],
                ),
            ],
            parity_group_z=[
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z1'),
                    _data_qubits=[QubitIDObj('D1'), QubitIDObj('D2'), QubitIDObj('D4'), QubitIDObj('D5')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z2'),
                    _data_qubits=[QubitIDObj('D3'), QubitIDObj('D6')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z3'),
                    _data_qubits=[QubitIDObj('D4'), QubitIDObj('D7')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z4'),
                    _data_qubits=[QubitIDObj('D5'), QubitIDObj('D6'), QubitIDObj('D8'), QubitIDObj('D9')]
                ),
            ],
            parity_group_x=[
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X1'),
                    _data_qubits=[QubitIDObj('D1'), QubitIDObj('D2')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X2'),
                    _data_qubits=[QubitIDObj('D2'), QubitIDObj('D3'), QubitIDObj('D5'), QubitIDObj('D6')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X3'),
                    _data_qubits=[QubitIDObj('D4'), QubitIDObj('D5'), QubitIDObj('D7'), QubitIDObj('D8')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X4'),
                    _data_qubits=[QubitIDObj('D8'), QubitIDObj('D9')]
                ),
            ],
            logical_observables=[
                LogicalObservable(
                    observable_basis=StabilizerType.STABILIZER_X,
                    data_qubit_projections={
                        QubitIDObj("D1"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D4"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D7"): StabilizerType.STABILIZER_X,
                    },
                    supporting_stabilizers=[
                        QubitIDObj("X1"),
                        QubitIDObj("X2"),
                        QubitIDObj("X3"),
                        QubitIDObj("X4"),
                    ],
                    default_projections=StabilizerType.STABILIZER_X
                ),
                LogicalObservable(
                    observable_basis=StabilizerType.STABILIZER_Y,
                    data_qubit_projections={
                        QubitIDObj("D1"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D4"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D7"): StabilizerType.STABILIZER_Y,
                        QubitIDObj("D8"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D9"): StabilizerType.STABILIZER_Z,
                    },
                    supporting_stabilizers=[
                        QubitIDObj("Z4"),
                        QubitIDObj("Z2"),
                    ],
                    default_projections=StabilizerType.STABILIZER_Z
                ),
                LogicalObservable(
                    observable_basis=StabilizerType.STABILIZER_Z,
                    data_qubit_projections={
                        QubitIDObj("D7"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D8"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D9"): StabilizerType.STABILIZER_Z,
                    },
                    supporting_stabilizers=[
                        QubitIDObj("Z1"),
                        QubitIDObj("Z2"),
                        QubitIDObj("Z3"),
                        QubitIDObj("Z4"),
                    ],
                    default_projections=StabilizerType.STABILIZER_Z
                )
            ],
            surface_code_layer=SurfaceTuna17Layer(),
        )
    # endregion


class Surface17Round4ZXXZCode(GenericSurfaceCode, IGenericSurfaceCodeLayer, metaclass=SingletonABCMeta):

    # region Class Constructor
    def __init__(self):
        super().__init__(
            gate_sequences=[
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D7'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D8'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D4'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X1'), QubitIDObj('D1'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z2'), QubitIDObj('D6'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D8'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D1'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D6'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X1'), QubitIDObj('D2'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z2'), QubitIDObj('D3'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D4'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D9'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D2'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z3'), QubitIDObj('D7'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X4'), QubitIDObj('D8'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D6'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D2'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D3'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z3'), QubitIDObj('D4'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X4'), QubitIDObj('D9'))),
                    ],
                ),
            ],
            parity_group_z=[
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z1'),
                    _data_qubits=[
                        (QubitIDObj('D4'), StabilizerType.STABILIZER_Z),
                        (QubitIDObj('D1'), StabilizerType.STABILIZER_X),
                        (QubitIDObj('D5'), StabilizerType.STABILIZER_X),
                        (QubitIDObj('D2'), StabilizerType.STABILIZER_Z),
                    ]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z2'),
                    _data_qubits=[
                        (QubitIDObj('D6'), StabilizerType.STABILIZER_Z),
                        (QubitIDObj('D3'), StabilizerType.STABILIZER_X),
                    ]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z3'),
                    _data_qubits=[
                        (QubitIDObj('D7'), StabilizerType.STABILIZER_X),
                        (QubitIDObj('D4'), StabilizerType.STABILIZER_Z),
                    ]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z4'),
                    _data_qubits=[
                        (QubitIDObj('D8'), StabilizerType.STABILIZER_Z),
                        (QubitIDObj('D5'), StabilizerType.STABILIZER_X),
                        (QubitIDObj('D9'), StabilizerType.STABILIZER_X),
                        (QubitIDObj('D6'), StabilizerType.STABILIZER_Z),
                    ]
                ),
            ],
            parity_group_x=[
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X1'),
                    _data_qubits=[
                        (QubitIDObj('D1'), StabilizerType.STABILIZER_Z),
                        (QubitIDObj('D2'), StabilizerType.STABILIZER_X),
                    ]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X2'),
                    _data_qubits=[
                        (QubitIDObj('D5'), StabilizerType.STABILIZER_Z),
                        (QubitIDObj('D6'), StabilizerType.STABILIZER_X),
                        (QubitIDObj('D2'), StabilizerType.STABILIZER_X),
                        (QubitIDObj('D3'), StabilizerType.STABILIZER_Z),
                    ]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X3'),
                    _data_qubits=[
                        (QubitIDObj('D7'), StabilizerType.STABILIZER_Z),
                        (QubitIDObj('D8'), StabilizerType.STABILIZER_X),
                        (QubitIDObj('D4'), StabilizerType.STABILIZER_X),
                        (QubitIDObj('D5'), StabilizerType.STABILIZER_Z),
                    ]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X4'),
                    _data_qubits=[
                        (QubitIDObj('D8'), StabilizerType.STABILIZER_X),
                        (QubitIDObj('D9'), StabilizerType.STABILIZER_Z),
                    ]
                ),
            ],
            logical_observables=[
                LogicalObservable(
                    observable_basis=StabilizerType.STABILIZER_X,
                    data_qubit_projections={
                        QubitIDObj("D1"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D2"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D3"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D4"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D5"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D6"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D7"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D8"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D9"): StabilizerType.STABILIZER_Z,
                    },
                    supporting_logical=[
                        QubitIDObj("D1"),
                        QubitIDObj("D4"),
                        QubitIDObj("D7"),
                    ],
                    supporting_stabilizers=[
                        QubitIDObj("X1"),
                        QubitIDObj("X2"),
                        QubitIDObj("X3"),
                        QubitIDObj("X4"),
                    ],
                    default_projections=StabilizerType.STABILIZER_X
                ),
                LogicalObservable(
                    observable_basis=StabilizerType.STABILIZER_Z,
                    data_qubit_projections={
                        QubitIDObj("D1"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D2"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D3"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D4"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D5"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D6"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D7"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D8"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D9"): StabilizerType.STABILIZER_X,
                    },
                    supporting_logical=[
                        QubitIDObj("D7"),
                        QubitIDObj("D8"),
                        QubitIDObj("D9"),
                    ],
                    supporting_stabilizers=[
                        QubitIDObj("Z1"),
                        QubitIDObj("Z2"),
                        QubitIDObj("Z3"),
                        QubitIDObj("Z4"),
                    ],
                    default_projections=StabilizerType.STABILIZER_Z
                )
            ],
            surface_code_layer=SurfaceTuna17Layer(),
        )
    # endregion


class Surface17Round8BCode(GenericSurfaceCode, IGenericSurfaceCodeLayer, metaclass=SingletonABCMeta):

    # region Class Constructor
    def __init__(self):
        super().__init__(
            gate_sequences=[
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D7'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X1'), QubitIDObj('D1'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D8'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D6'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X1'), QubitIDObj('D2'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D4'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D2'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X4'), QubitIDObj('D8'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D3'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X4'), QubitIDObj('D9'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D8'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D4'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z2'), QubitIDObj('D6'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D1'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z2'), QubitIDObj('D3'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D9'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z3'), QubitIDObj('D7'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D6'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D2'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z3'), QubitIDObj('D4'))),
                    ],
                ),
            ],
            parity_group_z=[
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z1'),
                    _data_qubits=[QubitIDObj('D1'), QubitIDObj('D2'), QubitIDObj('D4'), QubitIDObj('D5')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z2'),
                    _data_qubits=[QubitIDObj('D3'), QubitIDObj('D6')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z3'),
                    _data_qubits=[QubitIDObj('D4'), QubitIDObj('D7')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z4'),
                    _data_qubits=[QubitIDObj('D5'), QubitIDObj('D6'), QubitIDObj('D8'), QubitIDObj('D9')]
                ),
            ],
            parity_group_x=[
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X1'),
                    _data_qubits=[QubitIDObj('D1'), QubitIDObj('D2')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X2'),
                    _data_qubits=[QubitIDObj('D2'), QubitIDObj('D3'), QubitIDObj('D5'), QubitIDObj('D6')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X3'),
                    _data_qubits=[QubitIDObj('D4'), QubitIDObj('D5'), QubitIDObj('D7'), QubitIDObj('D8')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X4'),
                    _data_qubits=[QubitIDObj('D8'), QubitIDObj('D9')]
                ),
            ],
            logical_observables=[
                LogicalObservable(
                    observable_basis=StabilizerType.STABILIZER_X,
                    data_qubit_projections={
                        QubitIDObj("D1"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D4"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D7"): StabilizerType.STABILIZER_X,
                    },
                    supporting_stabilizers=[
                        QubitIDObj("X1"),
                        QubitIDObj("X2"),
                        QubitIDObj("X3"),
                        QubitIDObj("X4"),
                    ],
                    default_projections=StabilizerType.STABILIZER_X
                ),
                LogicalObservable(
                    observable_basis=StabilizerType.STABILIZER_Y,
                    data_qubit_projections={
                        QubitIDObj("D1"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D4"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D7"): StabilizerType.STABILIZER_Y,
                        QubitIDObj("D8"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D9"): StabilizerType.STABILIZER_Z,
                    },
                    supporting_stabilizers=[
                        QubitIDObj("Z4"),
                        QubitIDObj("Z2"),
                    ],
                    default_projections=StabilizerType.STABILIZER_Z
                ),
                LogicalObservable(
                    observable_basis=StabilizerType.STABILIZER_Z,
                    data_qubit_projections={
                        QubitIDObj("D7"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D8"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D9"): StabilizerType.STABILIZER_Z,
                    },
                    supporting_stabilizers=[
                        QubitIDObj("Z1"),
                        QubitIDObj("Z2"),
                        QubitIDObj("Z3"),
                        QubitIDObj("Z4"),
                    ],
                    default_projections=StabilizerType.STABILIZER_Z
                )
            ],
            surface_code_layer=SurfaceTuna17Layer(),
        )
    # endregion


class Surface17Round8CCode(GenericSurfaceCode, IGenericSurfaceCodeLayer, metaclass=SingletonABCMeta):

    # region Class Constructor
    def __init__(self):
        super().__init__(
            gate_sequences=[
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D7'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X1'), QubitIDObj('D1'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D8'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D4'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z2'), QubitIDObj('D6'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D8'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D6'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X1'), QubitIDObj('D2'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D1'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z2'), QubitIDObj('D3'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D4'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D2'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X4'), QubitIDObj('D8'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D9'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z3'), QubitIDObj('D7'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D3'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X4'), QubitIDObj('D9'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D6'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D2'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z3'), QubitIDObj('D4'))),
                    ],
                ),
            ],
            parity_group_z=[
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z1'),
                    _data_qubits=[QubitIDObj('D1'), QubitIDObj('D2'), QubitIDObj('D4'), QubitIDObj('D5')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z2'),
                    _data_qubits=[QubitIDObj('D3'), QubitIDObj('D6')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z3'),
                    _data_qubits=[QubitIDObj('D4'), QubitIDObj('D7')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z4'),
                    _data_qubits=[QubitIDObj('D5'), QubitIDObj('D6'), QubitIDObj('D8'), QubitIDObj('D9')]
                ),
            ],
            parity_group_x=[
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X1'),
                    _data_qubits=[QubitIDObj('D1'), QubitIDObj('D2')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X2'),
                    _data_qubits=[QubitIDObj('D2'), QubitIDObj('D3'), QubitIDObj('D5'), QubitIDObj('D6')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X3'),
                    _data_qubits=[QubitIDObj('D4'), QubitIDObj('D5'), QubitIDObj('D7'), QubitIDObj('D8')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X4'),
                    _data_qubits=[QubitIDObj('D8'), QubitIDObj('D9')]
                ),
            ],
            logical_observables=[
                LogicalObservable(
                    observable_basis=StabilizerType.STABILIZER_X,
                    data_qubit_projections={
                        QubitIDObj("D1"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D4"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D7"): StabilizerType.STABILIZER_X,
                    },
                    supporting_stabilizers=[
                        QubitIDObj("X1"),
                        QubitIDObj("X2"),
                        QubitIDObj("X3"),
                        QubitIDObj("X4"),
                    ],
                    default_projections=StabilizerType.STABILIZER_X
                ),
                LogicalObservable(
                    observable_basis=StabilizerType.STABILIZER_Y,
                    data_qubit_projections={
                        QubitIDObj("D1"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D4"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D7"): StabilizerType.STABILIZER_Y,
                        QubitIDObj("D8"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D9"): StabilizerType.STABILIZER_Z,
                    },
                    supporting_stabilizers=[
                        QubitIDObj("Z4"),
                        QubitIDObj("Z2"),
                    ],
                    default_projections=StabilizerType.STABILIZER_Z
                ),
                LogicalObservable(
                    observable_basis=StabilizerType.STABILIZER_Z,
                    data_qubit_projections={
                        QubitIDObj("D7"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D8"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D9"): StabilizerType.STABILIZER_Z,
                    },
                    supporting_stabilizers=[
                        QubitIDObj("Z1"),
                        QubitIDObj("Z2"),
                        QubitIDObj("Z3"),
                        QubitIDObj("Z4"),
                    ],
                    default_projections=StabilizerType.STABILIZER_Z
                )
            ],
            surface_code_layer=SurfaceTuna17Layer(),
        )
    # endregion


class Surface13CRound4Code(GenericSurfaceCode, IGenericSurfaceCodeLayer, metaclass=SingletonABCMeta):

    # region Class Constructor
    def __init__(self):
        super().__init__(
            gate_sequences=[
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D8'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D4'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z2'), QubitIDObj('D6'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D1'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z2'), QubitIDObj('D3'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D9'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z3'), QubitIDObj('D7'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D6'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D2'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z3'), QubitIDObj('D4'))),
                    ],
                ),
            ],
            parity_group_z=[
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z1'),
                    _data_qubits=[QubitIDObj('D1'), QubitIDObj('D2'), QubitIDObj('D4'), QubitIDObj('D5')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z2'),
                    _data_qubits=[QubitIDObj('D3'), QubitIDObj('D6')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z3'),
                    _data_qubits=[QubitIDObj('D4'), QubitIDObj('D7')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z4'),
                    _data_qubits=[QubitIDObj('D5'), QubitIDObj('D6'), QubitIDObj('D8'), QubitIDObj('D9')]
                ),
            ],
            parity_group_x=[
            ],
            logical_observables=[
                LogicalObservable(
                    observable_basis=StabilizerType.STABILIZER_Z,
                    data_qubit_projections={
                        QubitIDObj("D7"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D8"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D9"): StabilizerType.STABILIZER_Z,
                    },
                    supporting_stabilizers=[
                        QubitIDObj("Z1"),
                        QubitIDObj("Z2"),
                        QubitIDObj("Z3"),
                        QubitIDObj("Z4"),
                    ],
                    default_projections=StabilizerType.STABILIZER_Z
                )
            ],
            surface_code_layer=SurfaceTuna17Layer(),
        )
    # endregion


class Surface13DRound4Code(GenericSurfaceCode, IGenericSurfaceCodeLayer, metaclass=SingletonABCMeta):

    # region Class Constructor
    def __init__(self):
        super().__init__(
            gate_sequences=[
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D7'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X1'), QubitIDObj('D1'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D8'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D6'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X1'), QubitIDObj('D2'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D4'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D2'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X4'), QubitIDObj('D8'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D3'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X4'), QubitIDObj('D9'))),
                    ],
                ),
            ],
            parity_group_z=[
            ],
            parity_group_x=[
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X1'),
                    _data_qubits=[QubitIDObj('D1'), QubitIDObj('D2')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X2'),
                    _data_qubits=[QubitIDObj('D2'), QubitIDObj('D3'), QubitIDObj('D5'), QubitIDObj('D6')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X3'),
                    _data_qubits=[QubitIDObj('D4'), QubitIDObj('D5'), QubitIDObj('D7'), QubitIDObj('D8')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X4'),
                    _data_qubits=[QubitIDObj('D8'), QubitIDObj('D9')]
                ),
            ],
            logical_observables=[
                LogicalObservable(
                    observable_basis=StabilizerType.STABILIZER_X,
                    data_qubit_projections={
                        QubitIDObj("D1"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D4"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D7"): StabilizerType.STABILIZER_X,
                    },
                    supporting_stabilizers=[
                        QubitIDObj("X1"),
                        QubitIDObj("X2"),
                        QubitIDObj("X3"),
                        QubitIDObj("X4"),
                    ],
                    default_projections=StabilizerType.STABILIZER_X
                ),
            ],
            surface_code_layer=SurfaceTuna17Layer(),
        )
    # endregion


class Surface13ERound4Code(GenericSurfaceCode, IGenericSurfaceCodeLayer, metaclass=SingletonABCMeta):

    # region Class Constructor
    def __init__(self):
        super().__init__(
            gate_sequences=[
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D8'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D4'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D7'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D1'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D4'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D9'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D6'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D6'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D2'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D3'))),
                    ],
                ),
            ],
            parity_group_z=[
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z1'),
                    _data_qubits=[QubitIDObj('D1'), QubitIDObj('D2'), QubitIDObj('D4'), QubitIDObj('D5')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('X2'),
                    _data_qubits=[QubitIDObj('D3'), QubitIDObj('D6')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('X3'),
                    _data_qubits=[QubitIDObj('D4'), QubitIDObj('D7')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_Z,
                    _ancilla_qubit=QubitIDObj('Z4'),
                    _data_qubits=[QubitIDObj('D5'), QubitIDObj('D6'), QubitIDObj('D8'), QubitIDObj('D9')]
                ),
            ],
            parity_group_x=[
            ],
            logical_observables=[
                LogicalObservable(
                    observable_basis=StabilizerType.STABILIZER_Z,
                    data_qubit_projections={
                        QubitIDObj("D7"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D8"): StabilizerType.STABILIZER_Z,
                        QubitIDObj("D9"): StabilizerType.STABILIZER_Z,
                    },
                    supporting_stabilizers=[
                        QubitIDObj("Z1"),
                        QubitIDObj("X2"),
                        QubitIDObj("X3"),
                        QubitIDObj("Z4"),
                    ],
                    default_projections=StabilizerType.STABILIZER_Z
                )
            ],
            surface_code_layer=SurfaceTuna17Layer(),
        )
    # endregion


class Surface13FRound4Code(GenericSurfaceCode, IGenericSurfaceCodeLayer, metaclass=SingletonABCMeta):

    # region Class Constructor
    def __init__(self):
        super().__init__(
            gate_sequences=[
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D7'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D8'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D8'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D6'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z4'), QubitIDObj('D9'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D4'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D2'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D1'))),
                    ],
                ),
                GateSequenceLayer(
                    _park_operations=[
                    ],
                    _gate_operations=[
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X3'), QubitIDObj('D5'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('X2'), QubitIDObj('D3'))),
                        Operation.type_gate(EdgeIDObj(QubitIDObj('Z1'), QubitIDObj('D2'))),
                    ],
                ),
            ],
            parity_group_z=[
            ],
            parity_group_x=[
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('Z1'),
                    _data_qubits=[QubitIDObj('D1'), QubitIDObj('D2')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X2'),
                    _data_qubits=[QubitIDObj('D2'), QubitIDObj('D3'), QubitIDObj('D5'), QubitIDObj('D6')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('X3'),
                    _data_qubits=[QubitIDObj('D4'), QubitIDObj('D5'), QubitIDObj('D7'), QubitIDObj('D8')]
                ),
                ParityGroup(
                    _parity_type=StabilizerType.STABILIZER_X,
                    _ancilla_qubit=QubitIDObj('Z4'),
                    _data_qubits=[QubitIDObj('D8'), QubitIDObj('D9')]
                ),
            ],
            logical_observables=[
                LogicalObservable(
                    observable_basis=StabilizerType.STABILIZER_X,
                    data_qubit_projections={
                        QubitIDObj("D1"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D4"): StabilizerType.STABILIZER_X,
                        QubitIDObj("D7"): StabilizerType.STABILIZER_X,
                    },
                    supporting_stabilizers=[
                        QubitIDObj("Z1"),
                        QubitIDObj("X2"),
                        QubitIDObj("X3"),
                        QubitIDObj("Z4"),
                    ],
                    default_projections=StabilizerType.STABILIZER_X
                ),
            ],
            surface_code_layer=SurfaceTuna17Layer(),
        )
    # endregion


if __name__ == '__main__':
    from qce_circuit.visualization.visualize_layout.display_connectivity import (
        plot_gate_sequences,
        plot_stabilizer_specific_gate_sequences,
    )
    import matplotlib.pyplot as plt

    # plot_stabilizer_specific_gate_sequences(
    #     description=Surface13ARound4Code(),
    # )
    # plot_stabilizer_specific_gate_sequences(
    #     description=Surface13BRound4Code(),
    # )
    plot_stabilizer_specific_gate_sequences(
        description=Surface17Round8CCode(),
    )
    plt.show()
