# Generated Dfdl definition tests: daffodil parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import canonical
import payloads

SCHEMA = "nyse/arcaoptions/deepfeed/ArcaOptions_DeepFeed_v1_3_a.dfdl.xsd"
VALUES = ".github/tests/values/arcaoptions_deepfeed_v1_3_a"
MAP = canonical.load(VALUES, "map.json")
PARSER = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "arcaoptions_deepfeed_v1_3_a.parser")
DAFFODIL = os.environ.get("DAFFODIL", "daffodil")


class ArcaoptionsDeepfeedV13ATests(unittest.TestCase):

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

    def test_outrightmarketdepthbuymessage(self):
        values = canonical.load(VALUES, "outrightmarketdepthbuymessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/ArcaOptions.DeepFeed.Xdp.v1.3.a/OutrightMarketDepthBuyMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_outrightmarketdepthsellmessage(self):
        values = canonical.load(VALUES, "outrightmarketdepthsellmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/ArcaOptions.DeepFeed.Xdp.v1.3.a/OutrightMarketDepthSellMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_outrightseriesstatusmessage(self):
        values = canonical.load(VALUES, "outrightseriesstatusmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/ArcaOptions.DeepFeed.Xdp.v1.3.a/OutrightSeriesStatusMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_refreshoutrightmarketdepthbuymessage(self):
        values = canonical.load(VALUES, "refreshoutrightmarketdepthbuymessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/ArcaOptions.DeepFeed.Xdp.v1.3.a/RefreshOutrightMarketDepthBuyMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_refreshoutrightmarketdepthsellmessage(self):
        values = canonical.load(VALUES, "refreshoutrightmarketdepthsellmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/ArcaOptions.DeepFeed.Xdp.v1.3.a/RefreshOutrightMarketDepthSellMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_sequencenumberresetmessage(self):
        values = canonical.load(VALUES, "sequencenumberresetmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/ArcaOptions.DeepFeed.Xdp.v1.3.a/SequenceNumberResetMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_seriesindexmappingmessage(self):
        values = canonical.load(VALUES, "seriesindexmappingmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/ArcaOptions.DeepFeed.Xdp.v1.3.a/SeriesIndexMappingMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_streamidmessage(self):
        values = canonical.load(VALUES, "streamidmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/ArcaOptions.DeepFeed.Xdp.v1.3.a/StreamIdMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_underlyingindexmappingmessage(self):
        values = canonical.load(VALUES, "underlyingindexmappingmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/ArcaOptions.DeepFeed.Xdp.v1.3.a/UnderlyingIndexMappingMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_underlyingstatusmessage(self):
        values = canonical.load(VALUES, "underlyingstatusmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/ArcaOptions.DeepFeed.Xdp.v1.3.a/UnderlyingStatusMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")


if __name__ == "__main__":
    unittest.main()
