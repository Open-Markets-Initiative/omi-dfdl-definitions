# Generated Dfdl definition tests: daffodil parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import canonical
import payloads

SCHEMA = "coinbase/coinbasederivatives/ordersapi/CoinbaseDerivatives_OrdersApi_v1_4.dfdl.xsd"
VALUES = ".github/tests/values/coinbasederivatives_ordersapi_v1_4"
MAP = canonical.load(VALUES, "map.json")
PARSER = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "coinbasederivatives_ordersapi_v1_4.parser")
DAFFODIL = os.environ.get("DAFFODIL", "daffodil")


class CoinbasederivativesOrdersapiV14Tests(unittest.TestCase):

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

    def test_cancelordermessage(self):
        values = canonical.load(VALUES, "cancelordermessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/CancelOrderMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_cancelorderrejectmessage(self):
        values = canonical.load(VALUES, "cancelorderrejectmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/CancelOrderRejectMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_instrumentinfomessage(self):
        values = canonical.load(VALUES, "instrumentinfomessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/InstrumentInfoMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_instrumentinforequestmessage(self):
        values = canonical.load(VALUES, "instrumentinforequestmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/InstrumentInfoRequestMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_lastexecidmessage(self):
        values = canonical.load(VALUES, "lastexecidmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/LastExecIdMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_lastexecidrequestmessage(self):
        values = canonical.load(VALUES, "lastexecidrequestmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/LastExecIdRequestMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_loggedoutmessage(self):
        values = canonical.load(VALUES, "loggedoutmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/LoggedOutMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_logonconfmessage(self):
        values = canonical.load(VALUES, "logonconfmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/LogonConfMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_logonmessage(self):
        values = canonical.load(VALUES, "logonmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/LogonMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_logoutmessage(self):
        values = canonical.load(VALUES, "logoutmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/LogoutMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_masscancelorderackmessage(self):
        values = canonical.load(VALUES, "masscancelorderackmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/MassCancelOrderAckMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_masscancelordermessage(self):
        values = canonical.load(VALUES, "masscancelordermessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/MassCancelOrderMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_masscancelorderrejectmessage(self):
        values = canonical.load(VALUES, "masscancelorderrejectmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/MassCancelOrderRejectMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_newordermessage(self):
        values = canonical.load(VALUES, "newordermessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/NewOrderMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_ordercanceledmessage(self):
        values = canonical.load(VALUES, "ordercanceledmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/OrderCanceledMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_orderenteredmessage(self):
        values = canonical.load(VALUES, "orderenteredmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/OrderEnteredMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_orderfilledmessage(self):
        values = canonical.load(VALUES, "orderfilledmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/OrderFilledMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_orderrejectmessage(self):
        values = canonical.load(VALUES, "orderrejectmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/OrderRejectMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_orderreplacedmessage(self):
        values = canonical.load(VALUES, "orderreplacedmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/OrderReplacedMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_pingmessage(self):
        values = canonical.load(VALUES, "pingmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/PingMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_pongmessage(self):
        values = canonical.load(VALUES, "pongmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/PongMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_replaceordermessage(self):
        values = canonical.load(VALUES, "replaceordermessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/ReplaceOrderMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_setaccountmessage(self):
        values = canonical.load(VALUES, "setaccountmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/SetAccountMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_setackmessage(self):
        values = canonical.load(VALUES, "setackmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/SetAckMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_settradermessage(self):
        values = canonical.load(VALUES, "settradermessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/SetTraderMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_streamordermessage(self):
        values = canonical.load(VALUES, "streamordermessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/StreamOrderMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_unlocktradingackmessage(self):
        values = canonical.load(VALUES, "unlocktradingackmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/UnlockTradingAckMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_unlocktradingmessage(self):
        values = canonical.load(VALUES, "unlocktradingmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/CoinbaseDerivatives.OrdersApi.Sbe.v1.4/UnlockTradingMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")


if __name__ == "__main__":
    unittest.main()
