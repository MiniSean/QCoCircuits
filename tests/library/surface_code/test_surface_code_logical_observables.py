import unittest
import warnings
from qce_circuit.connectivity.intrf_channel_identifier import QubitIDObj
from qce_circuit.connectivity.intrf_connectivity_surface_code import StabilizerType
from qce_circuit.library.surface_code.surface_code_connectivity import (
    Surface17Round4Code,
    Surface17Round8Code,
)


class Surface17Round8LogicalObservableTestCase(unittest.TestCase):

    # region Setup
    def setUp(self) -> None:
        """Set up for every test case"""
        self.layout = Surface17Round8Code()
    # endregion

    # region Test Cases
    def test_observables_are_defined_without_fallback(self):
        """Tests that X and Z observables are defined, so no default-Z fallback warning is raised."""
        for basis in (StabilizerType.STABILIZER_X, StabilizerType.STABILIZER_Z):
            with self.subTest(basis=basis), warnings.catch_warnings():
                warnings.simplefilter("error")
                observable = self.layout.get_logical_observable(basis=basis)
                self.assertEqual(observable.observable_basis, basis)

    def test_x_observable_support(self):
        """Tests X observable support (left column) and its concordant X-stabilizers."""
        observable = self.layout.get_logical_observable(basis=StabilizerType.STABILIZER_X)
        self.assertEqual(observable.involved_data_qubit_ids, [QubitIDObj("D1"), QubitIDObj("D4"), QubitIDObj("D7")])
        self.assertEqual(
            observable.concordant_stabilizer_qubit_ids,
            [QubitIDObj("X1"), QubitIDObj("X2"), QubitIDObj("X3"), QubitIDObj("X4")],
        )
        self.assertEqual(observable.get_projection_basis(QubitIDObj("D5")), StabilizerType.STABILIZER_X)

    def test_z_observable_support(self):
        """Tests Z observable support (bottom row) and its concordant Z-stabilizers."""
        observable = self.layout.get_logical_observable(basis=StabilizerType.STABILIZER_Z)
        self.assertEqual(observable.involved_data_qubit_ids, [QubitIDObj("D7"), QubitIDObj("D8"), QubitIDObj("D9")])
        self.assertEqual(
            observable.concordant_stabilizer_qubit_ids,
            [QubitIDObj("Z1"), QubitIDObj("Z2"), QubitIDObj("Z3"), QubitIDObj("Z4")],
        )
        self.assertEqual(observable.get_projection_basis(QubitIDObj("D5")), StabilizerType.STABILIZER_Z)

    def test_matches_round4_code_with_same_parity_groups(self):
        """Tests that observables match Surface17Round4Code, which shares the parity groups."""
        reference = Surface17Round4Code()
        for basis in (StabilizerType.STABILIZER_X, StabilizerType.STABILIZER_Y, StabilizerType.STABILIZER_Z):
            with self.subTest(basis=basis):
                observable = self.layout.get_logical_observable(basis=basis)
                expected = reference.get_logical_observable(basis=basis)
                self.assertEqual(observable.involved_data_qubit_ids, expected.involved_data_qubit_ids)
                self.assertEqual(observable.concordant_stabilizer_qubit_ids, expected.concordant_stabilizer_qubit_ids)
    # endregion


if __name__ == '__main__':
    unittest.main()
