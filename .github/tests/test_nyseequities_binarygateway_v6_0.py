# Generated Dfdl definition tests: daffodil parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import canonical
import payloads

SCHEMA = "nyse/nyseequities/binarygateway/NyseEquities_BinaryGateway_v6_0.dfdl.xsd"
VALUES = ".github/tests/values/nyseequities_binarygateway_v6_0"
MAP = canonical.load(VALUES, "map.json")
PARSER_CLIENTPILLARMESSAGE = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "nyseequities_binarygateway_v6_0_clientpillarmessage.parser")
PARSER_SERVERPILLARMESSAGE = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "nyseequities_binarygateway_v6_0_serverpillarmessage.parser")
DAFFODIL = os.environ.get("DAFFODIL", "daffodil")


class NyseequitiesBinarygatewayV60Tests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        subprocess.run([DAFFODIL, "save-parser", "-s", SCHEMA, "-r", "clientPillarMessage", PARSER_CLIENTPILLARMESSAGE], check=True)
        subprocess.run([DAFFODIL, "save-parser", "-s", SCHEMA, "-r", "serverPillarMessage", PARSER_SERVERPILLARMESSAGE], check=True)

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

    def test_closeresponse(self):
        values = canonical.load(VALUES, "closeresponse.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.BinaryGateway.PillarStream.v6.0/CloseResponse.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER_SERVERPILLARMESSAGE, "serverPillarMessage", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_equitiessymbolreferencedatamessage(self):
        values = canonical.load(VALUES, "equitiessymbolreferencedatamessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.BinaryGateway.PillarStream.v6.0/EquitiesSymbolReferenceDataMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER_SERVERPILLARMESSAGE, "serverPillarMessage", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_executionreportmessage(self):
        values = canonical.load(VALUES, "executionreportmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.BinaryGateway.PillarStream.v6.0/ExecutionReportMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER_SERVERPILLARMESSAGE, "serverPillarMessage", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_heartbeat(self):
        values = canonical.load(VALUES, "heartbeat.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.BinaryGateway.PillarStream.v6.0/Heartbeat.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER_SERVERPILLARMESSAGE, "serverPillarMessage", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_loginmessage(self):
        values = canonical.load(VALUES, "loginmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.BinaryGateway.PillarStream.v6.0/LoginMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER_CLIENTPILLARMESSAGE, "clientPillarMessage", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_loginresponse(self):
        values = canonical.load(VALUES, "loginresponse.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.BinaryGateway.PillarStream.v6.0/LoginResponse.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER_SERVERPILLARMESSAGE, "serverPillarMessage", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_newordersingleandcancelreplacerequestmessage(self):
        values = canonical.load(VALUES, "newordersingleandcancelreplacerequestmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.BinaryGateway.PillarStream.v6.0/NewOrderSingleAndCancelReplaceRequestMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER_CLIENTPILLARMESSAGE, "clientPillarMessage", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_open(self):
        values = canonical.load(VALUES, "open.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.BinaryGateway.PillarStream.v6.0/Open.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER_CLIENTPILLARMESSAGE, "clientPillarMessage", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_openresponse(self):
        values = canonical.load(VALUES, "openresponse.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.BinaryGateway.PillarStream.v6.0/OpenResponse.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER_SERVERPILLARMESSAGE, "serverPillarMessage", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_orderandcancelreplaceacknowledgementmessage(self):
        values = canonical.load(VALUES, "orderandcancelreplaceacknowledgementmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.BinaryGateway.PillarStream.v6.0/OrderAndCancelReplaceAcknowledgementMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER_SERVERPILLARMESSAGE, "serverPillarMessage", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_streamavail(self):
        values = canonical.load(VALUES, "streamavail.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.BinaryGateway.PillarStream.v6.0/StreamAvail.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 0):
                parsed += 1
                checked += self.parse(PARSER_SERVERPILLARMESSAGE, "serverPillarMessage", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")


if __name__ == "__main__":
    unittest.main()
