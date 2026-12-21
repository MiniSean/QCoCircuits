import subprocess
import sys
import unittest
from typing import Tuple
from qce_circuit.connectivity.intrf_channel_identifier import (
    IQubitID,
    IEdgeID,
    QubitIDObj,
    EdgeIDObj,
    DirectedEdgeIDObj,
)

try:
    from pydantic import BaseModel, ConfigDict, ValidationError
except ImportError:  # pydantic is optional for qce_circuit
    BaseModel = None


@unittest.skipIf(BaseModel is None, "pydantic is not installed")
class PydanticIdentifierTestCase(unittest.TestCase):

    # region Test Cases
    def test_qubit_id_round_trip(self):
        """Tests a qubit-ID field serializes to its name and validates back to an equal QubitIDObj."""
        model = self._model(qubit=QubitIDObj("D1"))
        self.assertEqual(model.model_dump(mode="json")["qubit"], "D1")
        restored = type(model).model_validate_json(model.model_dump_json())
        self.assertEqual(restored, model)
        self.assertIsInstance(restored.qubit, QubitIDObj)

    def test_qubit_id_from_name(self):
        """Tests a qubit-ID field accepts a bare name."""
        self.assertEqual(self._model(qubit="Z1").qubit, QubitIDObj("Z1"))

    def test_edge_id_round_trip(self):
        """Tests an edge-ID field serializes to its qubit names in edge order and validates back to an equal edge."""
        model = self._model(edge=EdgeIDObj(QubitIDObj("Z1"), QubitIDObj("D1")))
        self.assertEqual(model.model_dump(mode="json")["edge"], ["Z1", "D1"])
        restored = type(model).model_validate_json(model.model_dump_json())
        self.assertEqual(restored, model)
        self.assertEqual(restored.edge, EdgeIDObj(QubitIDObj("D1"), QubitIDObj("Z1")))

    def test_edge_id_from_pair(self):
        """Tests an edge-ID field accepts a pair of qubit-IDs or names."""
        self.assertEqual(self._model(edge=("D1", QubitIDObj("Z1"))).edge, EdgeIDObj(QubitIDObj("D1"), QubitIDObj("Z1")))

    def test_concrete_annotation_keeps_its_type(self):
        """Tests a field annotated with a concrete edge type validates to that type."""

        class Directed(BaseModel):
            edge: DirectedEdgeIDObj

        self.assertIsInstance(Directed(edge=("D1", "Z1")).edge, DirectedEdgeIDObj)

    def test_tuple_of_ids_and_hashable_model(self):
        """Tests identifiers inside tuples of a frozen model validate, and the model stays hashable."""

        class Group(BaseModel):
            model_config = ConfigDict(frozen=True)
            qubits: Tuple[IQubitID, ...]

        group = Group(qubits=("D1", QubitIDObj("D2")))
        self.assertEqual(group.qubits, (QubitIDObj("D1"), QubitIDObj("D2")))
        self.assertEqual(hash(group), hash(Group(qubits=(QubitIDObj("D1"), "D2"))))

    def test_directed_edge_in_an_edge_field_becomes_undirected(self):
        """Tests a directed edge given to an IEdgeID field is held as an EdgeIDObj, so equality ignores the qubit order."""
        edge = self._model(edge=DirectedEdgeIDObj(QubitIDObj("Z1"), QubitIDObj("D1"))).edge
        self.assertIs(type(edge), EdgeIDObj)
        self.assertEqual(edge, EdgeIDObj(QubitIDObj("D1"), QubitIDObj("Z1")))

    def test_json_schema(self):
        """Tests models holding identifiers have a JSON schema: a string per qubit, a pair of strings per edge."""
        properties = type(self._model()).model_json_schema()["properties"]
        self.assertEqual(properties["qubit"]["type"], "string")
        self.assertEqual(properties["edge"]["type"], "array")

    def test_invalid_values_raise(self):
        """Tests values that are neither identifiers nor names are refused."""
        with self.assertRaises(ValidationError):
            self._model(qubit=3)
        with self.assertRaises(ValidationError):
            self._model(edge=("D1",))
    # endregion

    # region Class Methods
    @staticmethod
    def _model(**kwargs):
        class Holder(BaseModel):
            model_config = ConfigDict(frozen=True)
            qubit: IQubitID = QubitIDObj("D0")
            edge: IEdgeID = EdgeIDObj(QubitIDObj("D0"), QubitIDObj("Z0"))
        return Holder(**kwargs)
    # endregion


class LazyImportTestCase(unittest.TestCase):

    def test_identifiers_load_no_other_modules(self):
        """Tests importing the channel identifiers loads only their own modules (the package __init__ files are lazy)."""
        code = "import sys, qce_circuit.connectivity.intrf_channel_identifier; print(sorted(m for m in sys.modules if m.startswith('qce_circuit')))"
        result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True)
        self.assertEqual(result.stdout.strip(), str(sorted([
            "qce_circuit", "qce_circuit.connectivity", "qce_circuit.connectivity.intrf_channel_identifier",
            "qce_circuit.utilities", "qce_circuit.utilities.custom_exceptions",
        ])))

    def test_public_names_and_submodule_chains(self):
        """Tests public names resolve lazily and submodules stay reachable as attributes, as with the eager __init__."""
        import qce_circuit
        self.assertTrue(all(hasattr(qce_circuit, name) for name in qce_circuit.__all__))
        self.assertIsNotNone(qce_circuit.structure.circuit_operations.Rx90)
        self.assertFalse(hasattr(qce_circuit, "no_such_name"))


if __name__ == '__main__':
    unittest.main()
