# Generated Dfdl definition tests: daffodil parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import canonical
import payloads

SCHEMA = "cboe/titaniumconsolidated/indices/Cboe_TitaniumConsolidated_Indices_v1_4_13.dfdl.xsd"
VALUES = ".github/tests/values/cboe_titaniumconsolidated_indices_v1_4_13"
MAP = canonical.load(VALUES, "map.json")
PARSER = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "cboe_titaniumconsolidated_indices_v1_4_13.parser")
DAFFODIL = os.environ.get("DAFFODIL", "daffodil")


class CboeTitaniumconsolidatedIndicesV1413Tests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        subprocess.run([DAFFODIL, "save-parser", "-s", SCHEMA, "-r", "packet", PARSER], check=True)

    def parse(self, parser, root, payload, values):
        """Parse one payload, and hold every value daffodil read to the model's. True when the model lists values for it."""
        data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
        infoset = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "infoset.xml")
        with open(data, "wb") as handle:
            handle.write(payload)
        result = subprocess.run([DAFFODIL, "parse", "-P", parser, "-o", infoset, data], capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr.decode())

        listed = canonical.expected(values, payload)

        # bytes the model's own parser refuses are a shape it does not read yet: nothing to hold daffodil to
        if listed is None or "(refused)" in listed:
            return False

        with open(infoset, encoding="utf-8") as handle:
            problems = canonical.compare(MAP, root, listed, handle.read())

        self.assertEqual(problems, [], "daffodil and the model read different values:\n  " + "\n  ".join(problems[:10]))
        return True

    def test_contributorvaluemessage(self):
        values = canonical.load(VALUES, "contributorvaluemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/TitaniumConsolidated.Indices.Cgif.v1.4.13/ContributorValueMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_heartbeatmessage(self):
        values = canonical.load(VALUES, "heartbeatmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/TitaniumConsolidated.Indices.Cgif.v1.4.13/HeartbeatMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_indexdefinitionmessage(self):
        values = canonical.load(VALUES, "indexdefinitionmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/TitaniumConsolidated.Indices.Cgif.v1.4.13/IndexDefinitionMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_indexvaluemessage(self):
        values = canonical.load(VALUES, "indexvaluemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/TitaniumConsolidated.Indices.Cgif.v1.4.13/IndexValueMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_indexvaluewithstatusmessage(self):
        values = canonical.load(VALUES, "indexvaluewithstatusmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/TitaniumConsolidated.Indices.Cgif.v1.4.13/IndexValueWithStatusMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")


if __name__ == "__main__":
    unittest.main()
