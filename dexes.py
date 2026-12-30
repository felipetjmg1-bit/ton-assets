import logging
import yaml
from typing import Any, List

import requests
from pydantic import BaseModel


class Asset(BaseModel):
    name: str
    address: str
    symbol: str


class MegatonAsset(Asset):
    type: int
    isVisible: int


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

        # Missing safety metadata is not interpreted as a safe/approved asset.
        if any(item.get(field) is None for field in required_flags):
            logging.warning("skipping STON.fi asset at index %s: missing safety metadata", index)
            continue
        if any(not isinstance(item.get(field), str) or not item[field].strip() for field in required_values):
            logging.warning("skipping STON.fi asset at index %s: missing identity fields", index)
            continue

        if item["community"] or item["blacklisted"] or item["deprecated"] or item["kind"] != "Jetton":
            continue

        assets.append(
            Asset(
                name=item["display_name"],
                address=item["contract_address"],
                symbol=item["symbol"],
            )
        )
    return assets


def __get_stonfi_assets() -> List[Asset]:
    url = "https://api.ston.fi/v1/assets"
    response = requests.get(url, timeout=20)
    if response.status_code != 200:
        logging.error("failed to get stonfi assets: HTTP %s", response.status_code)
        return []
    try:
        return parse_stonfi_assets(response.json())
    except ValueError:
        logging.exception("failed to decode STON.fi assets response")
        return []


def __get_megaton_assets() -> List[Asset]:
    url = "https://megaton.fi/api/token/infoList"
    response = requests.get(url, timeout=20)
    if response.status_code != 200:
        logging.error("failed to get megaton assets: HTTP %s", response.status_code)
        return list()
    data = response.json()
    megaton_assets = [MegatonAsset(**item) for item in data]
    assets = list()
    for asset in megaton_assets:
        if asset.isVisible != 1 or asset.type != 2:
            continue
        assets.append(Asset(name=asset.name, address=asset.address, symbol=asset.symbol))
    return assets


def __get_dedust_assets() -> List[Asset]:
    url = "https://assets.dedust.io/list.json"
    response = requests.get(url, timeout=20)
    if response.status_code != 200:
        logging.error("failed to get dedust assets: HTTP %s", response.status_code)
        return list()
    data = response.json()
    assets = list()
    b_addrs = {"EQBiyZMUXvdnRYFUk3_R5uPdsR2ROI9mes_1S-jL1tIQDhDK"}
    for item in data:
        addr = item.get("address")
        if not addr or addr in b_addrs:
            continue
        assets.append(Asset(**item))
    return assets


def __get_backed_assets() -> List[Asset]:
    url = "https://api.backed.fi/api/v1/token"
    response = requests.get(url, timeout=20)
    if response.status_code != 200:
        logging.error("failed to get Backed assets: HTTP %s", response.status_code)
        return list()
    data = response.json()
    assets = list()
    for item in data['nodes']:
        ton_addr = ""
        for deployment in item["deployments"]:
            if deployment["network"].lower() == "ton":
                ton_addr = deployment["address"].removeprefix("ton:")
        if ton_addr == "":
            continue
        assets.append(Asset(name=item["name"], address=ton_addr, symbol=item["symbol"]))

    return assets


def update_stonfi_routers():
    response = requests.get("https://api.ston.fi/v1/routers", timeout=20)
    if response.status_code != 200:
        logging.error("failed to update stonfi routers: HTTP %s", response.status_code)
        return
    data = response.json()
    routers = list()
    for item in data['router_list']:
        routers.append({"address": item["address"], "name": "STON.fi DEX"})
    if len(routers) == 0:
        return
    with open("accounts/ston.yaml", "w") as f:
        yaml.safe_dump(routers, f, sort_keys=True, allow_unicode=True)
