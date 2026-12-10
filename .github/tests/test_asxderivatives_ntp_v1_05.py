# Generated Dfdl definition tests: daffodil parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import canonical
import payloads

SCHEMA = "asx/asxderivatives/ntp/AsxDerivatives_Ntp_v1_05.dfdl.xsd"
VALUES = ".github/tests/values/asxderivatives_ntp_v1_05"
MAP = canonical.load(VALUES, "map.json")
PARSER = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "asxderivatives_ntp_v1_05.parser")
DAFFODIL = os.environ.get("DAFFODIL", "daffodil")


class AsxderivativesNtpV105Tests(unittest.TestCase):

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
        for payload in payloads.of("omi-data-packets/Asx/AsxDerivatives.Ntp.Itch.v1.05/AddOrderMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_anomalousorderthresholdpublishmessage(self):
        values = canonical.load(VALUES, "anomalousorderthresholdpublishmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Asx/AsxDerivatives.Ntp.Itch.v1.05/AnomalousOrderThresholdPublishMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_auctionorderexecutedmessage(self):
        values = canonical.load(VALUES, "auctionorderexecutedmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Asx/AsxDerivatives.Ntp.Itch.v1.05/AuctionOrderExecutedMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_combinationorderexecutedmessage(self):
        values = canonical.load(VALUES, "combinationorderexecutedmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Asx/AsxDerivatives.Ntp.Itch.v1.05/CombinationOrderExecutedMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_combinationsymboldirectorymessage(self):
        values = canonical.load(VALUES, "combinationsymboldirectorymessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Asx/AsxDerivatives.Ntp.Itch.v1.05/CombinationSymbolDirectoryMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_combinationtradeexecutedmessage(self):
        values = canonical.load(VALUES, "combinationtradeexecutedmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Asx/AsxDerivatives.Ntp.Itch.v1.05/CombinationTradeExecutedMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_equilibriumpricemessage(self):
        values = canonical.load(VALUES, "equilibriumpricemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Asx/AsxDerivatives.Ntp.Itch.v1.05/EquilibriumPriceMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_futuresymboldirectorymessage(self):
        values = canonical.load(VALUES, "futuresymboldirectorymessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Asx/AsxDerivatives.Ntp.Itch.v1.05/FutureSymbolDirectoryMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_heartbeat(self):
        values = canonical.load(VALUES, "heartbeat.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Asx/AsxDerivatives.Ntp.Itch.v1.05/Heartbeat.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_impliedorderaddedmessage(self):
        values = canonical.load(VALUES, "impliedorderaddedmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Asx/AsxDerivatives.Ntp.Itch.v1.05/ImpliedOrderAddedMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_impliedorderdeletedmessage(self):
        values = canonical.load(VALUES, "impliedorderdeletedmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Asx/AsxDerivatives.Ntp.Itch.v1.05/ImpliedOrderDeletedMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_impliedorderreplacedmessage(self):
        values = canonical.load(VALUES, "impliedorderreplacedmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Asx/AsxDerivatives.Ntp.Itch.v1.05/ImpliedOrderReplacedMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_openhighlowlasttradeadjustmentmessage(self):
        values = canonical.load(VALUES, "openhighlowlasttradeadjustmentmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Asx/AsxDerivatives.Ntp.Itch.v1.05/OpenHighLowLastTradeAdjustmentMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_optionssymboldirectorymessage(self):
        values = canonical.load(VALUES, "optionssymboldirectorymessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Asx/AsxDerivatives.Ntp.Itch.v1.05/OptionsSymbolDirectoryMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_orderbookstatemessage(self):
        values = canonical.load(VALUES, "orderbookstatemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Asx/AsxDerivatives.Ntp.Itch.v1.05/OrderBookStateMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_orderdeletedmessage(self):
        values = canonical.load(VALUES, "orderdeletedmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Asx/AsxDerivatives.Ntp.Itch.v1.05/OrderDeletedMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_orderexecutedmessage(self):
        values = canonical.load(VALUES, "orderexecutedmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Asx/AsxDerivatives.Ntp.Itch.v1.05/OrderExecutedMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_ordervolumecancelledmessage(self):
        values = canonical.load(VALUES, "ordervolumecancelledmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Asx/AsxDerivatives.Ntp.Itch.v1.05/OrderVolumeCancelledMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_secondsmessage(self):
        values = canonical.load(VALUES, "secondsmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Asx/AsxDerivatives.Ntp.Itch.v1.05/SecondsMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_textmessage(self):
        values = canonical.load(VALUES, "textmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Asx/AsxDerivatives.Ntp.Itch.v1.05/TextMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_tradeexecutedmessage(self):
        values = canonical.load(VALUES, "tradeexecutedmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Asx/AsxDerivatives.Ntp.Itch.v1.05/TradeExecutedMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")


if __name__ == "__main__":
    unittest.main()
