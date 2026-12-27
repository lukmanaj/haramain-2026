"""Embed a Haramain dataset export in the Quarto page."""
import argparse
import csv
import json
from pathlib import Path

PAGE = Path(__file__).resolve().parent
FIELDS = {
    "prayers": ("prayer_id", "prayer_date", "city", "prayer_name", "source_url"),
    "prayer_imams": ("prayer_id", "imam_id", "imam_order"),
    "imams": ("imam_id", "imam_name"),
    "recitations": (
        "prayer_id", "passage_order", "surah_number", "ayah_start", "ayah_end",
        "source_ayah_reference", "verse_detail", "attribution",
    ),
    "surahs": ("surah_number", "surah_name"),
}


def embed(source):
    payload = {}
    for table, fields in FIELDS.items():
        with (source / f"{table}.csv").open(encoding="utf-8-sig", newline="") as file:
            rows = csv.DictReader(file)
            if rows.fieldnames is None or not set(fields).issubset(rows.fieldnames):
                raise ValueError(f"{table}.csv is missing required columns.")
            payload[table] = [{field: row[field] for field in fields} for row in rows]
    if not payload["prayers"]:
        raise ValueError("The export does not contain any prayers.")
    text = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    (PAGE / "assets" / "data.html").write_text(
        '<script id="haramain-data" type="application/json">\n' + text + "\n</script>\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Directory with the exported CSVs")
    embed(parser.parse_args().source)
