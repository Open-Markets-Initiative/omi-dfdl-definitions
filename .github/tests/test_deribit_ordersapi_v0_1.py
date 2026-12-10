# Generated Dfdl definition tests: daffodil parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import canonical
import payloads

SCHEMA = "coinbase/deribit/ordersapi/Deribit_OrdersApi_v0_1.dfdl.xsd"
VALUES = ".github/tests/values/deribit_ordersapi_v0_1"
MAP = canonical.load(VALUES, "map.json")
PARSER = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "deribit_ordersapi_v0_1.parser")
DAFFODIL = os.environ.get("DAFFODIL", "daffodil")


class DeribitOrdersapiV01Tests(unittest.TestCase):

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

    def test_amendorderrejectmessage(self):
        values = canonical.load(VALUES, "amendorderrejectmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/Deribit.OrdersApi.Sbe.v0.1/AmendOrderRejectMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_amendorderrequestmessage(self):
        values = canonical.load(VALUES, "amendorderrequestmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/Deribit.OrdersApi.Sbe.v0.1/AmendOrderRequestMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_amendorderresponsemessage(self):
        values = canonical.load(VALUES, "amendorderresponsemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/Deribit.OrdersApi.Sbe.v0.1/AmendOrderResponseMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_cancelorderrequestmessage(self):
        values = canonical.load(VALUES, "cancelorderrequestmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/Deribit.OrdersApi.Sbe.v0.1/CancelOrderRequestMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_cancelorderresponsemessage(self):
        values = canonical.load(VALUES, "cancelorderresponsemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/Deribit.OrdersApi.Sbe.v0.1/CancelOrderResponseMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_massquoterejectmessage(self):
        values = canonical.load(VALUES, "massquoterejectmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/Deribit.OrdersApi.Sbe.v0.1/MassQuoteRejectMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_massquoterequestmessage(self):
        values = canonical.load(VALUES, "massquoterequestmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/Deribit.OrdersApi.Sbe.v0.1/MassQuoteRequestMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_massquoteresponsemessage(self):
        values = canonical.load(VALUES, "massquoteresponsemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/Deribit.OrdersApi.Sbe.v0.1/MassQuoteResponseMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_neworderrejectmessage(self):
        values = canonical.load(VALUES, "neworderrejectmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/Deribit.OrdersApi.Sbe.v0.1/NewOrderRejectMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_neworderrequestmessage(self):
        values = canonical.load(VALUES, "neworderrequestmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/Deribit.OrdersApi.Sbe.v0.1/NewOrderRequestMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_neworderresponsemessage(self):
        values = canonical.load(VALUES, "neworderresponsemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/Deribit.OrdersApi.Sbe.v0.1/NewOrderResponseMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_orderfilledmessage(self):
        values = canonical.load(VALUES, "orderfilledmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Coinbase/Deribit.OrdersApi.Sbe.v0.1/OrderFilledMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")


if __name__ == "__main__":
    unittest.main()
