"""Structural parser fixtures are not empirical product observations."""
import tempfile
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET
import zipfile

from scripts.extract_registration_tables import extract_docx, reconcile

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
GROUP = "境内第三类医疗器械"


def fixture(path, rows, numbering_start=None):
    root = ET.Element(f"{{{W}}}document")
    table = ET.SubElement(ET.SubElement(root, f"{{{W}}}body"), f"{{{W}}}tbl")
    for cells in rows:
        row = ET.SubElement(table, f"{{{W}}}tr")
        for value in cells:
            cell = ET.SubElement(row, f"{{{W}}}tc")
            for paragraph in value.split("\n"):
                p = ET.SubElement(cell, f"{{{W}}}p")
                if numbering_start is not None and not value and len(cells) == 4:
                    props = ET.SubElement(ET.SubElement(p, f"{{{W}}}pPr"), f"{{{W}}}numPr")
                    for tag, val in [("ilvl", "0"), ("numId", "1")]:
                        ET.SubElement(props, f"{{{W}}}{tag}", {f"{{{W}}}val": val})
                ET.SubElement(ET.SubElement(p, f"{{{W}}}r"), f"{{{W}}}t").text = paragraph
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("word/document.xml", ET.tostring(root))
        if numbering_start is not None:
            archive.writestr("word/numbering.xml", f'''<w:numbering xmlns:w="{W}"><w:abstractNum w:abstractNumId="0"><w:lvl w:ilvl="0"><w:start w:val="{numbering_start}"/><w:numFmt w:val="decimal"/><w:lvlText w:val="%1"/></w:lvl></w:abstractNum><w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num></w:numbering>''')


class RegistrationTables(unittest.TestCase):
    def parse(self, rows):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "fixture.docx"
            fixture(path, rows)
            return extract_docx(path)

    def test_headers_sections_and_raw_reference_preserved(self):
        rows = self.parse([["序号", "产品名称", "注册人名称", "注册证编号"], [GROUP],
                           ["1", "parser fixture", "fixture issuer", "国械注准2023\n3210001"],
                           ["序号", "产品名称", "注册人名称", "注册证编号"]])
        self.assertEqual(rows[0]["registration_reference_raw"], "国械注准2023\n3210001")
        self.assertEqual(rows[0]["registration_reference"], "国械注准20233210001")
        self.assertEqual(reconcile(rows, 1, {GROUP: 1})["row_count"], 1)

    def test_source_anomaly_retained_without_repair(self):
        row = self.parse([[GROUP], ["1", "fixture", "issuer", "国械注准2023062010"]])[0]
        self.assertEqual(row["reference_format_status"], "source_format_anomaly")
        self.assertEqual(row["registration_reference"], "国械注准2023062010")

    def test_class_conflict_is_visible(self):
        row = self.parse([[GROUP], ["1", "fixture", "issuer", "国械注准20232210001"]])[0]
        self.assertEqual(row["reference_format_status"], "group_reference_class_conflict")

    def test_incomplete_and_empty_tables_fail(self):
        for rows in [[[GROUP], ["1", "missing cells"]], [["序号"]]]:
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                self.parse(rows)

    def test_reconciliation_rejects_missing_or_duplicate_rows(self):
        rows = self.parse([[GROUP], ["1", "fixture", "issuer", "国械注准20233210001"]])
        with self.assertRaises(ValueError):
            reconcile(rows, 2, {GROUP: 2})
        with self.assertRaises(ValueError):
            reconcile(rows + rows, 2, {GROUP: 2})

    def test_absent_group_must_have_zero_expected_count(self):
        rows = self.parse([[GROUP], ["1", "fixture", "issuer", "国械注准20233210001"]])
        self.assertEqual(reconcile(rows, 1, {GROUP: 1, "港澳台医疗器械": 0})["row_count"], 1)
        for count in [1, -1, "0"]:
            with self.subTest(count=count), self.assertRaises(ValueError):
                reconcile(rows, 1, {GROUP: 1, "港澳台医疗器械": count})

    def test_blank_sequence_is_retained_and_requires_explicit_waiver(self):
        rows = self.parse([[GROUP], ["", "fixture", "issuer", "国械注准20233210001"]])
        self.assertEqual(rows[0]["source_sequence"], "")
        self.assertEqual(rows[0]["source_sequence_status"], "unresolved_empty_text")
        with self.assertRaises(ValueError):
            reconcile(rows, 1, {GROUP: 1})
        result = reconcile(rows, 1, {GROUP: 1}, allow_source_discrepancies=True)
        self.assertEqual(result["reconciliation_status"], "source_discrepancy")

    def test_count_waiver_reports_mismatch_without_changing_rows(self):
        rows = self.parse([["港澳台器械"], ["1", "fixture", "issuer", "国械注许20233210001"]])
        result = reconcile(rows, 2, {"港澳台医疗器械": 2}, allow_source_discrepancies=True)
        self.assertEqual(result["row_count"], 1)
        self.assertEqual(result["group_counts"], {"港澳台医疗器械": 1})
        self.assertEqual(rows[0]["source_group"], "港澳台器械")
        self.assertTrue(result["discrepancies"])

    def test_automatic_sequence_uses_numbering_definition_not_row_position(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "fixture.docx"
            fixture(path, [[GROUP], ["", "fixture", "issuer", "国械注准20233210001"],
                           ["", "fixture", "issuer", "国械注准20233210002"]], numbering_start=174)
            rows = extract_docx(path)
        self.assertEqual([r["source_sequence"] for r in rows], ["174", "175"])
        self.assertEqual(rows[0]["source_sequence_raw"], "")
        self.assertEqual(rows[0]["source_sequence_status"], "automatic_numbering_decoded")
        with self.assertRaises(ValueError):
            reconcile(rows, 2, {GROUP: 2})


if __name__ == "__main__":
    unittest.main()
