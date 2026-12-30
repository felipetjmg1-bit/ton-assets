import unittest

from dexes import parse_stonfi_assets


def asset(**overrides):
    value = {
        "contract_address": "0:" + "a" * 64,
        "display_name": "Example Jetton",
        "symbol": "EX",
        "kind": "Jetton",
        "community": False,
        "deprecated": False,
        "blacklisted": False,
    }
    value.update(overrides)
    return value


class ParseStonfiAssetsTests(unittest.TestCase):
    def test_accepts_complete_non_flagged_jetton(self):
        result = parse_stonfi_assets({"asset_list": [asset()]})
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].symbol, "EX")

    def test_skips_asset_when_safety_flag_is_missing(self):
        item = asset()
        del item["blacklisted"]
        self.assertEqual(parse_stonfi_assets({"asset_list": [item]}), [])

    def test_skips_blacklisted_or_community_asset(self):
        self.assertEqual(parse_stonfi_assets({"asset_list": [asset(blacklisted=True)]}), [])
        self.assertEqual(parse_stonfi_assets({"asset_list": [asset(community=True)]}), [])

    def test_skips_non_jetton_assets(self):
        self.assertEqual(parse_stonfi_assets({"asset_list": [asset(kind="NFT")] }), [])

    def test_handles_invalid_response_shape(self):
        self.assertEqual(parse_stonfi_assets({"assets": []}), [])


if __name__ == "__main__":
    unittest.main()
