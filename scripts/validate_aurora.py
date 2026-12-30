#!/usr/bin/env python3
"""Validate AURORA I.D catalog metadata; this does not audit or verify an on-chain contract."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

import yaml

DEFAULT_FILE = Path(__file__).resolve().parents[1] / "jettons" / "Aurora.yaml"
RAW_TON_ADDRESS = re.compile(r"^-?\\d+:[0-9a-fA-F]{64}$")
EXPECTED = {
    "address": "0:e5bac0f8f3e2311a85832c1b0b144b355da314aaa2065ba8521eb6dd8033c3af",
    "name": "AURORA I.D",
    "symbol": "AUR I.D",
    "decimals": 9,
}


def validate(path: Path = DEFAULT_FILE) -> list[str]:
    errors: list[str] = []
    try:
        data: Any = yaml.safe_load(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return [f"Arquivo não encontrado: {path}"]
    except (OSError, yaml.YAMLError) as exc:
        return [f"Não foi possível ler YAML: {exc}"]

    if not isinstance(data, dict):
        return ["O documento deve conter um único objeto YAML."]
    for key, expected in EXPECTED.items():
        if data.get(key) != expected:
            errors.append(f"{key}: esperado {expected!r}, recebido {data.get(key)!r}")
    address = data.get("address")
    if not isinstance(address, str) or not RAW_TON_ADDRESS.fullmatch(address):
        errors.append("address deve estar em formato raw TON: workchain:64-hex.")
    allowed = {"address", "name", "symbol", "decimals", "description", "image", "social", "websites", "coinmarketcap", "coingecko"}
    unknown = set(data) - allowed
    if unknown:
        errors.append(f"Campos não reconhecidos: {', '.join(sorted(unknown))}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", type=Path, default=DEFAULT_FILE, help="Caminho do YAML do token.")
    args = parser.parse_args()
    errors = validate(args.file)
    if errors:
        for error in errors:
            print(f"ERRO: {error}", file=sys.stderr)
        return 1
    print(f"Metadados AURORA I.D válidos: {args.file}")
    print("Nota: validação de catálogo não comprova contrato, supply ou estado on-chain.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
