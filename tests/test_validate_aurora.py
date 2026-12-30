import tempfile
import unittest
from pathlib import Path

import yaml

from scripts.validate_aurora import validate


VALID = {
    "address": "0:e5bac0f8f3e2311a85832c1b0b144b355da314aaa2065ba8521eb6dd8033c3af",
    "name": "AURORA I.D",
    "symbol": "AUR I.D",
    "decimals": 9,
}


class ValidateAuroraTests(unittest.TestCase):
    def write_yaml(self, data):
        temp = tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", suffix=".yaml", delete=False)
        with temp:
            yaml.safe_dump(data, temp, allow_unicode=True)
        self.addCleanup(Path(temp.name).unlink, missing_ok=True)
        return Path(temp.name)

    def test_accepts_expected_metadata(self):
        self.assertEqual(validate(self.write_yaml(VALID)), [])

    def test_rejects_wrong_decimals(self):
        data = dict(VALID, decimals=8)
        self.assertTrue(any("decimals" in error for error in validate(self.write_yaml(data))))

    def test_rejects_invalid_address(self):
        data = dict(VALID, address="not-a-ton-address")
        self.assertTrue(any("address" in error for error in validate(self.write_yaml(data))))

    def test_rejects_other_well_formed_master_address(self):
        data = dict(VALID, address="0:" + "1" * 64)
        self.assertTrue(any("address" in error for error in validate(self.write_yaml(data))))

    def test_rejects_unknown_fields(self):
        data = dict(VALID, max_supply=100000000)
        self.assertTrue(any("Campos não reconhecidos" in error for error in validate(self.write_yaml(data))))

    def test_rejects_non_mapping_yaml(self):
        self.assertTrue(validate(self.write_yaml(["not", "a", "mapping"])))


if __name__ == "__main__":
    unittest.main()
