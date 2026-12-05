"""EXERCICE : compléter l'orchestration et l'écriture du rapport."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from validator import validate_envelope


def read_fixture(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def produce_report(payload: dict, output: Path) -> dict:
    # TODO : valider l'enveloppe puis écrire le rapport normalisé
    # de manière atomique (fichier temporaire + os.replace).
    raise NotImplementedError("Compléter produce_report")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mock", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("reports/audit.json"))
    args = parser.parse_args(argv)
    try:
        report = produce_report(read_fixture(args.mock), args.output)
    except Exception as ex:
        print(f"ÉCHEC AUDIT : {ex}")
        return 2
    print(f"Rapport validé : {args.output} — {len(report['findings'])} constat(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
