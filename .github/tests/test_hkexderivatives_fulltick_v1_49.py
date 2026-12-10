# Generated Dfdl definition tests: daffodil parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import canonical
import payloads

SCHEMA = "hkex/hkexderivatives/fulltick/HkexDerivatives_FullTick_v1_49.dfdl.xsd"
VALUES = ".github/tests/values/hkexderivatives_fulltick_v1_49"
MAP = canonical.load(VALUES, "map.json")
PARSER = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "hkexderivatives_fulltick_v1_49.parser")
DAFFODIL = os.environ.get("DAFFODIL", "daffodil")


class HkexderivativesFulltickV149Tests(unittest.TestCase):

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

    def test_addordermessage(self):
        values = canonical.load(VALUES, "addordermessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Hkex/HkexDerivatives.FullTick.Omd.v1.49/AddOrderMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_calculatedopeningpricemessage(self):
        values = canonical.load(VALUES, "calculatedopeningpricemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Hkex/HkexDerivatives.FullTick.Omd.v1.49/CalculatedOpeningPriceMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_combinationdefinitionmessage(self):
        values = canonical.load(VALUES, "combinationdefinitionmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Hkex/HkexDerivatives.FullTick.Omd.v1.49/CombinationDefinitionMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_deleteordermessage(self):
        values = canonical.load(VALUES, "deleteordermessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Hkex/HkexDerivatives.FullTick.Omd.v1.49/DeleteOrderMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_marketstatusmessage(self):
        values = canonical.load(VALUES, "marketstatusmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Hkex/HkexDerivatives.FullTick.Omd.v1.49/MarketStatusMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_quoterequest(self):
        values = canonical.load(VALUES, "quoterequest.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Hkex/HkexDerivatives.FullTick.Omd.v1.49/QuoteRequest.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_refreshcomplete(self):
        values = canonical.load(VALUES, "refreshcomplete.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Hkex/HkexDerivatives.FullTick.Omd.v1.49/RefreshComplete.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_seriesdefinitionbasemessage(self):
        values = canonical.load(VALUES, "seriesdefinitionbasemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Hkex/HkexDerivatives.FullTick.Omd.v1.49/SeriesDefinitionBaseMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_seriesdefinitionextendedmessage(self):
        values = canonical.load(VALUES, "seriesdefinitionextendedmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Hkex/HkexDerivatives.FullTick.Omd.v1.49/SeriesDefinitionExtendedMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_trademessage(self):
        values = canonical.load(VALUES, "trademessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Hkex/HkexDerivatives.FullTick.Omd.v1.49/TradeMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")


if __name__ == "__main__":
    unittest.main()
