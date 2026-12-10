# Generated Dfdl definition tests: daffodil parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import canonical
import payloads

SCHEMA = "cme/globex/mdp3/Cme_Globex_Mdp3_v1_9.dfdl.xsd"
VALUES = ".github/tests/values/cme_globex_mdp3_v1_9"
MAP = canonical.load(VALUES, "map.json")
PARSER = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "cme_globex_mdp3_v1_9.parser")
DAFFODIL = os.environ.get("DAFFODIL", "daffodil")


class CmeGlobexMdp3V19Tests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        subprocess.run([DAFFODIL, "save-parser", "-s", SCHEMA, "-r", "udpPacket", PARSER], check=True)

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

    def test_adminheartbeat(self):
        values = canonical.load(VALUES, "adminheartbeat.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cme/Globex.Mdp3.Sbe.v1.9/AdminHeartbeat.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "udpPacket", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_mdincrementalrefreshbook(self):
        values = canonical.load(VALUES, "mdincrementalrefreshbook.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cme/Globex.Mdp3.Sbe.v1.9/MdIncrementalRefreshBook.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "udpPacket", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_mdincrementalrefreshlimitsbanding(self):
        values = canonical.load(VALUES, "mdincrementalrefreshlimitsbanding.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cme/Globex.Mdp3.Sbe.v1.9/MdIncrementalRefreshLimitsBanding.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "udpPacket", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_mdincrementalrefreshorderbook(self):
        values = canonical.load(VALUES, "mdincrementalrefreshorderbook.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cme/Globex.Mdp3.Sbe.v1.9/MdIncrementalRefreshOrderBook.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "udpPacket", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_mdincrementalrefreshsessionstatistics(self):
        values = canonical.load(VALUES, "mdincrementalrefreshsessionstatistics.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cme/Globex.Mdp3.Sbe.v1.9/MdIncrementalRefreshSessionStatistics.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "udpPacket", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_mdincrementalrefreshtradesummary(self):
        values = canonical.load(VALUES, "mdincrementalrefreshtradesummary.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cme/Globex.Mdp3.Sbe.v1.9/MdIncrementalRefreshTradeSummary.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "udpPacket", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_mdincrementalrefreshvolume(self):
        values = canonical.load(VALUES, "mdincrementalrefreshvolume.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cme/Globex.Mdp3.Sbe.v1.9/MdIncrementalRefreshVolume.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "udpPacket", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_mdinstrumentdefinitionspread(self):
        values = canonical.load(VALUES, "mdinstrumentdefinitionspread.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cme/Globex.Mdp3.Sbe.v1.9/MdInstrumentDefinitionSpread.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "udpPacket", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_quoterequest(self):
        values = canonical.load(VALUES, "quoterequest.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cme/Globex.Mdp3.Sbe.v1.9/QuoteRequest.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "udpPacket", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_securitystatus(self):
        values = canonical.load(VALUES, "securitystatus.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cme/Globex.Mdp3.Sbe.v1.9/SecurityStatus.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "udpPacket", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")


if __name__ == "__main__":
    unittest.main()
