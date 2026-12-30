import logging
from dataclasses import dataclass
from typing import Any, List

import requests
import yaml


@dataclass
class Asset:
    name: str
    address: str
    symbol: str


@dataclass
class MegatonAsset(Asset):
    type: int
    isVisible: int


def _get_json(url: str, source: str) -> Any:
    """Fetch external catalog data without letting network failures crash generation."""
    try:
        response = requests.get(url, timeout=20)
        response.raise_for_status()
        return response.json()
    except (requests.RequestException, ValueError) as exc:
        logging.error("failed to fetch %s data: %s", source, exc)
        return None


def parse_stonfi_assets(payload: Any) -> List[Asset]:
    """Parse STON.fi assets conservatively; omit entries with missing safety flags."""
    if not isinstance(payload, dict) or not isinstance(payload.get("asset_list"), list):
        logging.error("invalid STON.fi asset response: asset_list is missing or is not a list")
        return []

    assets: List[Asset] = []
    required_flags = ("community", "blacklisted", "deprecated", "kind")
    required_values = ("contract_address", "display_name", "symbol")

    for index, item in enumerate(payload["asset_list"]):
        if not isinstance(item, dict):
            logging.warning("skipping malformed STON.fi asset at index %s", index)
            continue
        if any(item.get(field) is None for field in required_flags):
            logging.warning("skipping STON.fi asset at index %s: missing safety metadata", index)
            continue
        if any(not isinstance(item.get(field), str) or not item[field].strip() for field in required_values):
            logging.warning("skipping STON.fi asset at index %s: missing identity fields", index)
            continue
        if item["community"] or item["blacklisted"] or item["deprecated"] or item["kind"] != "Jetton":
            continue
        assets.append(Asset(name=item["display_name"], address=item["contract_address"], symbol=item["symbol"]))
    return assets


def __get_stonfi_assets() -> List[Asset]:
    data = _get_json("https://api.ston.fi/v1/assets", "STON.fi assets")
    return parse_stonfi_assets(data) if data is not None else []


def __get_megaton_assets() -> List[Asset]:
    data = _get_json("https://megaton.fi/api/token/infoList", "Megaton assets")
    if not isinstance(data, list):
        return []
    assets = []
    for item in data:
        try:
            asset = MegatonAsset(**item)
        except (TypeError, ValueError):
            logging.warning("skipping malformed Megaton asset")
            continue
        if asset.isVisible != 1 or asset.type != 2:
            continue
        assets.append(Asset(name=asset.name, address=asset.address, symbol=asset.symbol))
    return assets


def __get_dedust_assets() -> List[Asset]:
    data = _get_json("https://assets.dedust.io/list.json", "DeDust assets")
    if not isinstance(data, list):
        return []
    assets = []
    b_addrs = {"EQBiyZMUXvdnRYFUk3_R5uPdsR2ROI9mes_1S-jL1tIQDhDK"}
    for item in data:
        if not isinstance(item, dict):
            continue
        addr = item.get("address")
        if not addr or addr in b_addrs:
            continue
        try:
            assets.append(Asset(**item))
        except (TypeError, ValueError):
            logging.warning("skipping malformed DeDust asset")
    return assets


def __get_backed_assets() -> List[Asset]:
    data = _get_json("https://api.backed.fi/api/v1/token", "Backed assets")
    if not isinstance(data, dict) or not isinstance(data.get("nodes"), list):
        return []
    assets = []
    for item in data["nodes"]:
        if not isinstance(item, dict) or not isinstance(item.get("deployments"), list):
            continue
        ton_addr = ""
        for deployment in item["deployments"]:
            if not isinstance(deployment, dict):
                continue
            if deployment.get("network", "").lower() == "ton" and isinstance(deployment.get("address"), str):
                ton_addr = deployment["address"].removeprefix("ton:")
        if not ton_addr:
            continue
        try:
            assets.append(Asset(name=item["name"], address=ton_addr, symbol=item["symbol"]))
        except (KeyError, TypeError, ValueError):
            logging.warning("skipping malformed Backed asset")
    return assets


def update_stonfi_routers():
    data = _get_json("https://api.ston.fi/v1/routers", "STON.fi routers")
    if not isinstance(data, dict) or not isinstance(data.get("router_list"), list):
        return
    routers = []
    for item in data["router_list"]:
        if isinstance(item, dict) and isinstance(item.get("address"), str):
            routers.append({"address": item["address"], "name": "STON.fi DEX"})
    if not routers:
        return
    with open("accounts/ston.yaml", "w", encoding="utf-8") as f:
        yaml.safe_dump(routers, f, sort_keys=True, allow_unicode=True)
