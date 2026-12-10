# Generated Dfdl definition tests: daffodil parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import canonical
import payloads

SCHEMA = "cboe/c1options/complex/C1Options_Complex_Pitch_v2_1_18.dfdl.xsd"
VALUES = ".github/tests/values/c1options_complex_pitch_v2_1_18"
MAP = canonical.load(VALUES, "map.json")
PARSER = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "c1options_complex_pitch_v2_1_18.parser")
DAFFODIL = os.environ.get("DAFFODIL", "daffodil")


class C1optionsComplexPitchV2118Tests(unittest.TestCase):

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

    def test_auctioncancelmessage(self):
        values = canonical.load(VALUES, "auctioncancelmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/C1Options.Complex.Pitch.v2.1.18/AuctionCancelMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_auctionnotificationmessage(self):
        values = canonical.load(VALUES, "auctionnotificationmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/C1Options.Complex.Pitch.v2.1.18/AuctionNotificationMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_auctionupdatemessage(self):
        values = canonical.load(VALUES, "auctionupdatemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/C1Options.Complex.Pitch.v2.1.18/AuctionUpdateMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_complexinstrumentdefinitionexpandedmessage(self):
        values = canonical.load(VALUES, "complexinstrumentdefinitionexpandedmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/C1Options.Complex.Pitch.v2.1.18/ComplexInstrumentDefinitionExpandedMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_deleteordermessage(self):
        values = canonical.load(VALUES, "deleteordermessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/C1Options.Complex.Pitch.v2.1.18/DeleteOrderMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_heartbeat(self):
        values = canonical.load(VALUES, "heartbeat.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/C1Options.Complex.Pitch.v2.1.18/Heartbeat.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_modifyordershortmessage(self):
        values = canonical.load(VALUES, "modifyordershortmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/C1Options.Complex.Pitch.v2.1.18/ModifyOrderShortMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_orderexecutedmessage(self):
        values = canonical.load(VALUES, "orderexecutedmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/C1Options.Complex.Pitch.v2.1.18/OrderExecutedMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_symbolmappingmessage(self):
        values = canonical.load(VALUES, "symbolmappingmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/C1Options.Complex.Pitch.v2.1.18/SymbolMappingMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_timemessage(self):
        values = canonical.load(VALUES, "timemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/C1Options.Complex.Pitch.v2.1.18/TimeMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")


if __name__ == "__main__":
    unittest.main()
