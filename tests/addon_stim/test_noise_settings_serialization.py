import unittest
from dataclasses import fields
from qce_circuit.addon_stim.noise_settings_manager import NoiseSettings


class NoiseSettingsSerializationTestCase(unittest.TestCase):

    def test_every_default_field_is_serialized(self):
        """Tests that to_dict writes every 'default_*' field, so from_dict cannot silently fall back to a default."""
        serialized: dict = NoiseSettings().to_dict()
        for field_name in (field.name for field in fields(NoiseSettings) if field.name.startswith("default_")):
            with self.subTest(field=field_name):
                self.assertIn(field_name, serialized)

    def test_round_trip_keeps_non_default_values(self):
        """Tests that from_dict(to_dict()) returns equal settings when every default value is changed."""
        settings = NoiseSettings(
            default_t1=1e-5,
            default_t2=2e-5,
            default_t2_echo=3e-5,
            default_assignment_error=0.02,
            default_single_qubit_gate_error=0.003,
            default_two_qubit_gate_error=0.01,
        )
        self.assertEqual(NoiseSettings.from_dict(settings.to_dict()), settings)


if __name__ == "__main__":
    unittest.main()
