# Generated Dfdl definition tests: daffodil parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import canonical
import payloads

SCHEMA = "b3/b3derivatives/binaryentrypoint/B3Derivatives_BinaryEntryPoint_v8_3.dfdl.xsd"
VALUES = ".github/tests/values/b3derivatives_binaryentrypoint_v8_3"
MAP = canonical.load(VALUES, "map.json")
PARSER = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "b3derivatives_binaryentrypoint_v8_3.parser")
DAFFODIL = os.environ.get("DAFFODIL", "daffodil")


class B3derivativesBinaryentrypointV83Tests(unittest.TestCase):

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

    def test_businessmessagerejectmessage(self):
        values = canonical.load(VALUES, "businessmessagerejectmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/BusinessMessageRejectMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_establishackmessage(self):
        values = canonical.load(VALUES, "establishackmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/EstablishAckMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_establishmessage(self):
        values = canonical.load(VALUES, "establishmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/EstablishMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_establishrejectmessage(self):
        values = canonical.load(VALUES, "establishrejectmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/EstablishRejectMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_executionreportcancelmessage(self):
        values = canonical.load(VALUES, "executionreportcancelmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/ExecutionReportCancelMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_executionreportmodifymessage(self):
        values = canonical.load(VALUES, "executionreportmodifymessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/ExecutionReportModifyMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_executionreportnewmessage(self):
        values = canonical.load(VALUES, "executionreportnewmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/ExecutionReportNewMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_executionreportrejectmessage(self):
        values = canonical.load(VALUES, "executionreportrejectmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/ExecutionReportRejectMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_executionreporttrademessage(self):
        values = canonical.load(VALUES, "executionreporttrademessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/ExecutionReportTradeMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_negotiatemessage(self):
        values = canonical.load(VALUES, "negotiatemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/NegotiateMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_negotiaterejectmessage(self):
        values = canonical.load(VALUES, "negotiaterejectmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/NegotiateRejectMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_newordercrossmessage(self):
        values = canonical.load(VALUES, "newordercrossmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/NewOrderCrossMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_newordersinglemessage(self):
        values = canonical.load(VALUES, "newordersinglemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/NewOrderSingleMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_ordercancelreplacerequestmessage(self):
        values = canonical.load(VALUES, "ordercancelreplacerequestmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/OrderCancelReplaceRequestMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_ordercancelrequestmessage(self):
        values = canonical.load(VALUES, "ordercancelrequestmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/OrderCancelRequestMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_ordermassactionreportmessage(self):
        values = canonical.load(VALUES, "ordermassactionreportmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/OrderMassActionReportMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_ordermassactionrequestmessage(self):
        values = canonical.load(VALUES, "ordermassactionrequestmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/OrderMassActionRequestMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_retransmissionmessage(self):
        values = canonical.load(VALUES, "retransmissionmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/RetransmissionMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_retransmitrejectmessage(self):
        values = canonical.load(VALUES, "retransmitrejectmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/RetransmitRejectMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_retransmitrequestmessage(self):
        values = canonical.load(VALUES, "retransmitrequestmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/RetransmitRequestMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_sequencemessage(self):
        values = canonical.load(VALUES, "sequencemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/SequenceMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_simplemodifyordermessage(self):
        values = canonical.load(VALUES, "simplemodifyordermessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/SimpleModifyOrderMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_simplenewordermessage(self):
        values = canonical.load(VALUES, "simplenewordermessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/SimpleNewOrderMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_terminatemessage(self):
        values = canonical.load(VALUES, "terminatemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/B3/B3Derivatives.BinaryEntryPoint.Sbe.v8.3/TerminateMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")


if __name__ == "__main__":
    unittest.main()
