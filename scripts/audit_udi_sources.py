#!/usr/bin/env python3
"""Bounded, read-only inspection of preserved UDI XML; outputs stay local.

This is a structural audit, not an AI screen or an approval cohort. The parser
accepts only the observed unnamespaced bulk wrapper, or a standalone deviceInfo
fixture. It never repairs XML or salvages individual fields from unreadable
records. Supply an explicit JSON plan; no machine-specific paths are built in.
"""

import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET


FIELDS = (
    "cpmctymc", "spmc", "ggxh", "ylqxzcrbarmc", "zczbhhzbapzbh",
    "flbm", "cpms", "qtxxdwzlj",
)
STATES = ("absent", "empty", "whitespace_only", "nonempty", "repeated",
          "structured", "unreadable_record")
RECORD = re.compile(rb"<device>.*?</device>", re.S)
PREFIX = re.compile(
    rb'\s*(?:<\?xml[^?]*\?>\s*)?<udid version="1\.0">\s*'
    rb'<header\b[^>]*>.*?</header>\s*<devices>\s*', re.S
)
SUFFIX = re.compile(rb"\s*</devices>\s*</udid>\s*")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def stamp(path):
    s = path.stat()
    return {"bytes": s.st_size, "mtime_ns": s.st_mtime_ns,
            "inode": s.st_ino, "device": s.st_dev}


def scalar_state(record, tag):
    elements = record.findall(tag)
    if not elements:
        return "absent"
    if len(elements) != 1:
        return "repeated"
    element = elements[0]
    if len(element) or element.attrib:
        return "structured"
    if element.text is None or element.text == "":
        return "empty"
    if not element.text.strip():
        return "whitespace_only"
    return "nonempty"


def record_slices(data):
    """Prove complete restricted wrapper coverage before splitting records."""
    # Comments, DTDs, CDATA and noninitial processing instructions are outside
    # this bounded implementation, even when legal XML. Fail closed.
    if b"<!" in data or b"<?" in re.sub(rb'^\s*<\?xml[^?]*\?>', b'', data):
        raise ValueError("unsupported_markup")
    prefix = PREFIX.match(data)
    if not prefix:
        raise ValueError("unsupported_bulk_wrapper")
    header = ET.fromstring(re.search(rb"<header\b.*?</header>", prefix[0], re.S)[0])
    records = list(RECORD.finditer(data, prefix.end()))
    if len(records) != data.count(b"<device>") or len(records) != data.count(b"</device>"):
        raise ValueError("ambiguous_record_boundaries")
    cursor = prefix.end()
    for match in records:
        if data[cursor:match.start()].strip():
            raise ValueError("uncovered_inter_record_bytes")
        cursor = match.end()
    if not SUFFIX.fullmatch(data[cursor:]):
        raise ValueError("uncovered_suffix")
    claim = header.findtext("numberRkeyecordXML")
    if claim is None or int(claim) != len(records):
        raise ValueError("part_count_disagrees_with_observed_boundaries")
    return records, {c.tag: c.text for c in header}


def audit_bytes(data, standalone=False):
    result = {"fields": {f: Counter({s: 0 for s in STATES}) for f in FIELDS},
              "layouts": Counter(), "unreadable": [], "examples": [],
              "urls": [], "records": 0, "readable_records": 0}
    if standalone:
        root = ET.fromstring(data)
        if root.tag != "deviceInfo" or root.attrib:
            raise ValueError("unsupported_standalone_root")
        slices = [(0, len(data), data)]
        result["header"] = None
    else:
        matches, result["header"] = record_slices(data)
        slices = [(m.start(), m.end(), m[0]) for m in matches]
    try:
        ET.fromstring(data)
        result["whole_file_xml"] = "well_formed"
    except ET.ParseError as error:
        result["whole_file_xml"] = "malformed"
        result["whole_file_error_position"] = list(error.position)
    for ordinal, (start, end, raw) in enumerate(slices, 1):
        result["records"] += 1
        try:
            record = ET.fromstring(raw)
        except ET.ParseError as error:
            result["unreadable"].append({"ordinal": ordinal, "start": start,
                                         "end": end, "sha256": digest(raw),
                                         "error_position": list(error.position)})
            for f in FIELDS:
                result["fields"][f]["unreadable_record"] += 1
            continue
        if record.tag not in ("device", "deviceInfo") or record.attrib:
            raise ValueError("unsupported_record_root")
        result["readable_records"] += 1
        result["layouts"]["/".join(c.tag for c in record)] += 1
        states = {f: scalar_state(record, f) for f in FIELDS}
        for f, state in states.items():
            result["fields"][f][state] += 1
        # Only selected product fields leave the parser. No contact subtrees,
        # full records, or arbitrary strings from exception messages are saved.
        selected = {f: record.findtext(f) for f in FIELDS if states[f] == "nonempty"}
        locator = {"ordinal": ordinal, "start": start, "end": end,
                   "record_sha256": digest(raw)}
        if states["qtxxdwzlj"] == "nonempty":
            result["urls"].append({**locator, **selected})
        text = " ".join(selected.values())
        if len(result["examples"]) < 8 and states["cpms"] == "nonempty":
            result["examples"].append({**locator, **selected})
        if re.search("软件|人工智能|辅助诊断", text):
            # Discovery leads only: this is not a validated AI eligibility rule.
            result.setdefault("software_text_leads", []).append({**locator, **selected})
    for counts in result["fields"].values():
        assert sum(counts.values()) == result["records"]
    assert result["readable_records"] + len(result["unreadable"]) == result["records"]
    return result


def run(plan_path, output):
    plan_bytes = plan_path.read_bytes()
    plan = json.loads(plan_bytes)
    output.mkdir(parents=True, exist_ok=False)
    manifest = {"started_utc": datetime.now(timezone.utc).isoformat(),
                "plan_sha256": digest(plan_bytes), "plan": plan,
                "script_sha256": digest(Path(__file__).read_bytes()),
                "files": [], "scope": "selected parts and fixtures only"}
    # A durable pre-processing manifest binds every source before extraction.
    for item in plan["files"]:
        path = Path(item["path"])
        before = stamp(path)
        data = path.read_bytes()
        sha = digest(data)
        if before != stamp(path):
            raise ValueError("source_changed_during_preflight")
        if sha != item["expected_sha256"]:
            raise ValueError("source_hash_mismatch")
        manifest["files"].append({**item, "sha256": sha, "pre_stat": before})
    (output / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    aggregate = defaultdict(lambda: {"records": 0, "readable_records": 0,
                                    "unreadable_records": 0, "files": 0,
                                    "layouts": Counter(),
                                    "fields": {f: Counter({s: 0 for s in STATES}) for f in FIELDS}})
    for item in manifest["files"]:
        path = Path(item["path"])
        data = path.read_bytes()
        if digest(data) != item["sha256"] or stamp(path) != item["pre_stat"]:
            raise ValueError("source_changed_before_extraction")
        result = audit_bytes(data, standalone=item.get("standalone", False))
        result["source"] = item
        result["post_sha256"] = digest(path.read_bytes())
        result["post_stat"] = stamp(path)
        if result["post_sha256"] != item["sha256"] or result["post_stat"] != item["pre_stat"]:
            raise ValueError("source_changed_after_extraction")
        (output / (item["id"] + ".json")).write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
        group = aggregate[item["group"]]
        group["files"] += 1
        group["records"] += result["records"]
        group["readable_records"] += result["readable_records"]
        group["unreadable_records"] += len(result["unreadable"])
        group["layouts"].update(result["layouts"])
        for f in FIELDS:
            group["fields"][f].update(result["fields"][f])
    (output / "summary.json").write_text(json.dumps(aggregate, indent=2, ensure_ascii=False) + "\n")
    manifest["completed_utc"] = datetime.now(timezone.utc).isoformat()
    manifest["status"] = "complete"
    (output / "completion.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({k: {"files": v["files"], "records": v["records"],
                          "unreadable_records": v["unreadable_records"]}
                      for k, v in aggregate.items()}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    run(args.plan, args.output)
