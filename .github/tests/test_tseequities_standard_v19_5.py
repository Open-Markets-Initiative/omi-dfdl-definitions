# Generated Dfdl definition tests: daffodil parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import canonical
import payloads

SCHEMA = "jpx/tseequities/standard/TseEquities_Standard_v19_5.dfdl.xsd"
VALUES = ".github/tests/values/tseequities_standard_v19_5"
MAP = canonical.load(VALUES, "map.json")
PARSER = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "tseequities_standard_v19_5.parser")
DAFFODIL = os.environ.get("DAFFODIL", "daffodil")


class TseequitiesStandardV195Tests(unittest.TestCase):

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

    def test_controlmessage(self):
        values = canonical.load(VALUES, "controlmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/ControlMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_marketordermessage(self):
        values = canonical.load(VALUES, "marketordermessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/MarketOrderMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_openhighlowandcurrentpricemessage(self):
        values = canonical.load(VALUES, "openhighlowandcurrentpricemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/OpenHighLowAndCurrentPriceMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_overundermessage(self):
        values = canonical.load(VALUES, "overundermessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/OverUnderMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_quote10message(self):
        values = canonical.load(VALUES, "quote10message.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/Quote10Message.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_quote1message(self):
        values = canonical.load(VALUES, "quote1message.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/Quote1Message.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_quote2message(self):
        values = canonical.load(VALUES, "quote2message.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/Quote2Message.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_quote3message(self):
        values = canonical.load(VALUES, "quote3message.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/Quote3Message.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_quote4message(self):
        values = canonical.load(VALUES, "quote4message.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/Quote4Message.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_quote5message(self):
        values = canonical.load(VALUES, "quote5message.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/Quote5Message.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_quote6message(self):
        values = canonical.load(VALUES, "quote6message.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/Quote6Message.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_quote7message(self):
        values = canonical.load(VALUES, "quote7message.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/Quote7Message.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_quote8message(self):
        values = canonical.load(VALUES, "quote8message.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/Quote8Message.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_quote9message(self):
        values = canonical.load(VALUES, "quote9message.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/Quote9Message.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_statusinformationmessage(self):
        values = canonical.load(VALUES, "statusinformationmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/StatusInformationMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_tradingvolumemessage(self):
        values = canonical.load(VALUES, "tradingvolumemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/TradingVolumeMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_turnovermessage(self):
        values = canonical.load(VALUES, "turnovermessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/TurnoverMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_updatenomessage(self):
        values = canonical.load(VALUES, "updatenomessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/UpdateNoMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_vwapmessage(self):
        values = canonical.load(VALUES, "vwapmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/VwapMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")


if __name__ == "__main__":
    unittest.main()
