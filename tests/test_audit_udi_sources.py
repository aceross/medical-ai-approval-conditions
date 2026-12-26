"""Synthetic parser checks, never empirical observations."""
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location(
    "audit", Path(__file__).resolve().parents[1] / "scripts/audit_udi_sources.py")
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


def bulk(*records):
    return (b'<udid version="1.0"><header><numberRkeyecordXML>'
            + str(len(records)).encode() + b'</numberRkeyecordXML></header><devices>'
            + b''.join(b'<device>' + r + b'</device>' for r in records)
            + b'</devices></udid>')


class ParserChecks(unittest.TestCase):
    def test_field_states_and_entities(self):
        root = audit.ET.fromstring(b'<device><spmc/><ggxh> </ggxh>'
                                  b'<cpms>A &amp; B</cpms><flbm>x</flbm>'
                                  b'<flbm>y</flbm><qtxxdwzlj><x/></qtxxdwzlj></device>')
        expected = {'cpmctymc': 'absent', 'spmc': 'empty', 'ggxh': 'whitespace_only',
                    'cpms': 'nonempty', 'flbm': 'repeated', 'qtxxdwzlj': 'structured'}
        for field, state in expected.items():
            self.assertEqual(audit.scalar_state(root, field), state)

    def test_malformed_record_kept_separate_without_repair(self):
        result = audit.audit_bytes(bulk(b'<cpms>bad\x02text</cpms>', b'<cpms>ok</cpms>'))
        self.assertEqual(result['records'], 2)
        self.assertEqual(result['whole_file_xml'], 'malformed')
        self.assertEqual(result['readable_records'], 1)
        self.assertEqual(result['fields']['ggxh']['unreadable_record'], 1)
        self.assertEqual(result['fields']['cpms']['nonempty'], 1)

    def test_uncovered_or_ambiguous_bytes_rejected(self):
        source = bulk(b'<cpms>ok</cpms>')
        variants = [source.replace(b'<device>', b'oops<device>'),
                    source.replace(b'<cpms>ok</cpms>', b'<device></device>'),
                    source.replace(b'</udid>', b'</udid>trailing'),
                    source.replace(b'<devices>', b'<devices xmlns="urn:x">'),
                    source.replace(b'<numberRkeyecordXML>1', b'<numberRkeyecordXML>2')]
        for value in variants:
            with self.subTest(value=value), self.assertRaises(ValueError):
                audit.audit_bytes(value)

    def test_unsupported_markup_rejected(self):
        for value in [b'<!--x-->', b'<![CDATA[x]]>', b'<?processing x?>']:
            with self.subTest(value=value), self.assertRaises(ValueError):
                audit.audit_bytes(bulk(value))

    def test_contact_values_not_exported(self):
        result = audit.audit_bytes(bulk(b'<cpms>example</cpms>'
                                      b'<contactList><qylxryx>SECRET</qylxryx></contactList>'))
        self.assertNotIn('SECRET', audit.json.dumps(result))

    def test_standalone_schema_kept_separate(self):
        result = audit.audit_bytes(b'<deviceInfo><cpms>example</cpms></deviceInfo>', True)
        self.assertEqual(result['records'], 1)
        self.assertIsNone(result['header'])


if __name__ == '__main__':
    unittest.main()
