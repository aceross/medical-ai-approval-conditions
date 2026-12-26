#!/usr/bin/env python3
"""Extract specified NMPA monthly DOCX tables, without deciding AI eligibility.

Legacy DOC conversion is external and must be recorded in the acquisition manifest.
The plan binds each input hash, expected total and announced group totals.
"""

import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile

NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
GROUPS = {"境内第三类医疗器械": "3", "进口第三类医疗器械": "3",
          "进口第二类医疗器械": "2", "港澳台医疗器械": "", "港澳台器械": ""}
REFERENCE = re.compile(r"国械注[准进许](20\d{2})([123])\d{6}\Z")


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def cell_text(cell):
    return "\n".join("".join(t.text or "" for t in p.findall(".//w:t", NS))
                     for p in cell.findall("w:p", NS)).strip()


def automatic_numbers(root, numbering):
    """Decode only explicit single-level decimal lists; never infer from row order."""
    values, counters = {}, {}
    for paragraph in root.findall(".//w:p", NS):
        props = paragraph.find("w:pPr/w:numPr", NS)
        if props is None or numbering is None:
            continue
        num_id, level = props.find("w:numId", NS), props.find("w:ilvl", NS)
        if num_id is None or level is None or level.get(f"{{{NS['w']}}}val") != "0":
            continue
        key = num_id.get(f"{{{NS['w']}}}val")
        num = numbering.find(f"w:num[@w:numId='{key}']", NS)
        if num is None or num.find("w:lvlOverride", NS) is not None:
            continue
        abstract_id = num.find("w:abstractNumId", NS)
        if abstract_id is None:
            continue
        aid = abstract_id.get(f"{{{NS['w']}}}val")
        abstract = numbering.find(f"w:abstractNum[@w:abstractNumId='{aid}']", NS)
        if abstract is None or len(abstract.findall("w:lvl", NS)) != 1:
            continue
        lvl = abstract.find("w:lvl[@w:ilvl='0']", NS)
        if lvl is None:
            continue
        spec = {child.tag.rsplit('}', 1)[-1]: child.get(f"{{{NS['w']}}}val") for child in lvl}
        if spec.get("numFmt") != "decimal" or spec.get("lvlText") != "%1" or not (spec.get("start") or "").isdigit():
            continue
        counters[key] = counters.get(key, int(spec["start"]) - 1) + 1
        values[id(paragraph)] = str(counters[key])
    return values


def extract_docx(path):
    with zipfile.ZipFile(path) as archive:
        root = ET.fromstring(archive.read("word/document.xml"))
        numbering = (ET.fromstring(archive.read("word/numbering.xml"))
                     if "word/numbering.xml" in archive.namelist() else None)
    numbers = automatic_numbers(root, numbering)
    rows = []
    group = None
    for ti, table in enumerate(root.findall(".//w:tbl", NS), 1):
        for ri, row in enumerate(table.findall("w:tr", NS), 1):
            cells = [cell_text(c) for c in row.findall("w:tc", NS)]
            raw_sequence = cells[0] if cells else ""
            sequence_status = "literal_text"
            if len(cells) == 4 and not cells[0]:
                paragraphs = row.findall("w:tc", NS)[0].findall("w:p", NS)
                if len(paragraphs) == 1 and id(paragraphs[0]) in numbers:
                    cells[0] = numbers[id(paragraphs[0])]
                    sequence_status = "automatic_numbering_decoded"
            nonempty = [c for c in cells if c]
            if not nonempty or cells[0] == "序号":
                continue
            if len(nonempty) == 1 and nonempty[0] in GROUPS:
                group = nonempty[0]
                continue
            missing_sequence = (len(cells) == 4 and not cells[0] and
                                all(cells[1:]) and
                                REFERENCE.fullmatch(re.sub(r"\s+", "", cells[3])))
            if not cells or not (re.fullmatch(r"\d+", cells[0]) or missing_sequence):
                raise ValueError(f"Unrecognised table row {ti}:{ri}: {cells!r}")
            if len(cells) != 4 or not group or not all(cells[1:]):
                raise ValueError(f"Incomplete product row {ti}:{ri}: {cells!r}")
            reference = re.sub(r"\s+", "", cells[3])
            match = REFERENCE.fullmatch(reference)
            group_class = GROUPS[group]
            ref_class = match[2] if match else ""
            state = "valid_format" if match else "source_format_anomaly"
            if group_class and ref_class and group_class != ref_class:
                state = "group_reference_class_conflict"
            rows.append({"table_index": ti, "row_index": ri,
                         "source_sequence": cells[0], "source_group": group,
                         "source_sequence_raw": raw_sequence,
                         "source_sequence_status": "unresolved_empty_text" if missing_sequence else sequence_status,
                         "product_name": cells[1], "registrant_name": cells[2],
                         "registration_reference_raw": cells[3],
                         "registration_reference": reference,
                         "reference_format_status": state,
                         "class_from_group": group_class,
                         "class_from_reference": ref_class})
    if not rows:
        raise ValueError("No product rows recovered; an empty extraction is not success")
    return rows


def reconcile(rows, expected_total, expected_groups, allow_source_discrepancies=False):
    if any(type(n) is not int or n < 0 for n in expected_groups.values()):
        raise ValueError("Expected group counts must be non-negative integers")
    expected_groups = {group: n for group, n in expected_groups.items() if n}
    counts = dict(Counter("港澳台医疗器械" if r["source_group"] == "港澳台器械"
                          else r["source_group"] for r in rows))
    discrepancies = []
    if len(rows) != expected_total or counts != expected_groups:
        discrepancies.append(f"Announced/extracted counts differ: {len(rows)}, {counts}")
    if [r["source_sequence"] for r in rows] != [str(n) for n in range(1, len(rows) + 1)]:
        discrepancies.append("Source sequence is missing, duplicated or out of order")
    if discrepancies and not allow_source_discrepancies:
        raise ValueError("; ".join(discrepancies))
    return {"row_count": len(rows), "group_counts": counts,
            "reconciliation_status": "source_discrepancy" if discrepancies else "reconciled",
            "discrepancies": discrepancies,
            "distinct_reference_strings": len({r["registration_reference"] for r in rows}),
            "reference_states": dict(Counter(r["reference_format_status"] for r in rows))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    plan = json.loads(args.plan.read_text())
    if args.out.exists():
        parser.error("Output directory already exists; preserve earlier runs")
    all_rows, results, inputs = [], [], []
    for item in plan["inputs"]:
        path = Path(item["input_path"])
        if sha256(Path(item["source_path"])) != item["source_sha256"]:
            raise ValueError(f"Original source hash mismatch: {item['source_path']}")
        if sha256(path) != item["input_sha256"]:
            raise ValueError(f"Input hash mismatch: {path}")
        rows = extract_docx(path)
        permit_discrepancies = item.get("allow_source_discrepancies") is True
        if permit_discrepancies and not item.get("discrepancy_reason"):
            raise ValueError("A source-discrepancy exception requires a recorded reason")
        result = reconcile(rows, item["expected_total"], item["expected_groups"], permit_discrepancies)
        results.append(dict(month=item["month"], source_id=item["source_id"], **result))
        inputs.append(dict(item))
        for ordinal, row in enumerate(rows, 1):
            all_rows.append({"frame_record_id": f"FR{item['month'].replace('-', '')}-{ordinal:04d}",
                             "row_ordinal": ordinal,
                             "month": item["month"], "source_id": item["source_id"],
                             "source_sha256": item["source_sha256"], **row})
    if len({r["frame_record_id"] for r in all_rows}) != len(all_rows):
        raise ValueError("Duplicate frame identifiers across plan inputs")
    args.out.mkdir(parents=True)
    manifest = {"plan_sha256": sha256(args.plan), "script_sha256": sha256(Path(__file__)),
                "inputs": inputs, "scope": "Row extraction and reconciliation only; no AI eligibility or decision-type adjudication"}
    (args.out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    with (args.out / "rows.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(all_rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(all_rows)
    (args.out / "reconciliation.json").write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n")
    (args.out / "completion.json").write_text(json.dumps({
        "status": "completed", "rows_sha256": sha256(args.out / "rows.csv"),
        "reconciliation_sha256": sha256(args.out / "reconciliation.json")}, indent=2) + "\n")
    print(json.dumps({"months": len(results), "row_occurrences": len(all_rows),
                      "distinct_reference_strings": len({r['registration_reference'] for r in all_rows})}))


if __name__ == "__main__":
    main()
