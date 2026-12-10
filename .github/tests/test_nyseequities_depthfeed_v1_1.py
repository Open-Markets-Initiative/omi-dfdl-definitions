# Generated Dfdl definition tests: daffodil parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import canonical
import payloads

SCHEMA = "nyse/nyseequities/depthfeed/NyseEquities_DepthFeed_v1_1.dfdl.xsd"
VALUES = ".github/tests/values/nyseequities_depthfeed_v1_1"
MAP = canonical.load(VALUES, "map.json")
PARSER = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "nyseequities_depthfeed_v1_1.parser")
DAFFODIL = os.environ.get("DAFFODIL", "daffodil")


class NyseequitiesDepthfeedV11Tests(unittest.TestCase):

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

    def test_deltamessage(self):
        values = canonical.load(VALUES, "deltamessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.DepthFeed.Pillar.v1.1/DeltaMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_imbalancemessage(self):
        values = canonical.load(VALUES, "imbalancemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.DepthFeed.Pillar.v1.1/ImbalanceMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_securitystatusmessage(self):
        values = canonical.load(VALUES, "securitystatusmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.DepthFeed.Pillar.v1.1/SecurityStatusMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")


if __name__ == "__main__":
    unittest.main()
