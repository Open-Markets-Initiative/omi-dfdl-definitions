# Generated Dfdl definition tests: daffodil parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import canonical
import payloads

SCHEMA = "cme/globex/mdp3/Cme_Globex_Mdp3_v1_12.dfdl.xsd"
VALUES = ".github/tests/values/cme_globex_mdp3_v1_12"
MAP = canonical.load(VALUES, "map.json")
PARSER_CLIENTTCPPACKET = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "cme_globex_mdp3_v1_12_clienttcppacket.parser")
PARSER_SERVERTCPPACKET = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "cme_globex_mdp3_v1_12_servertcppacket.parser")
DAFFODIL = os.environ.get("DAFFODIL", "daffodil")


class CmeGlobexMdp3V112Tests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        subprocess.run([DAFFODIL, "save-parser", "-s", SCHEMA, "-r", "clientTcpPacket", PARSER_CLIENTTCPPACKET], check=True)
        subprocess.run([DAFFODIL, "save-parser", "-s", SCHEMA, "-r", "serverTcpPacket", PARSER_SERVERTCPPACKET], check=True)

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

    def test_marketdatarequest(self):
        values = canonical.load(VALUES, "marketdatarequest.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cme/Globex.Mdp3.Sbe.v1.12/MarketDataRequest.pcap"):
            for message in payloads.messages(payload, 14, 2, "little", 14):
                parsed += 1
                checked += self.parse(PARSER_CLIENTTCPPACKET, "clientTcpPacket", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_mdincrementalrefreshbooklongqty(self):
        values = canonical.load(VALUES, "mdincrementalrefreshbooklongqty.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cme/Globex.Mdp3.Sbe.v1.12/MdIncrementalRefreshBookLongQty.pcap"):
            for message in payloads.messages(payload, 14, 2, "little", 14):
                parsed += 1
                checked += self.parse(PARSER_SERVERTCPPACKET, "serverTcpPacket", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_mdincrementalrefreshtradesummarylongqty(self):
        values = canonical.load(VALUES, "mdincrementalrefreshtradesummarylongqty.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cme/Globex.Mdp3.Sbe.v1.12/MdIncrementalRefreshTradeSummaryLongQty.pcap"):
            for message in payloads.messages(payload, 14, 2, "little", 14):
                parsed += 1
                checked += self.parse(PARSER_SERVERTCPPACKET, "serverTcpPacket", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_mdinstrumentdefinitionfx(self):
        values = canonical.load(VALUES, "mdinstrumentdefinitionfx.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cme/Globex.Mdp3.Sbe.v1.12/MdInstrumentDefinitionFx.pcap"):
            for message in payloads.messages(payload, 14, 2, "little", 14):
                parsed += 1
                checked += self.parse(PARSER_SERVERTCPPACKET, "serverTcpPacket", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_requestack(self):
        values = canonical.load(VALUES, "requestack.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cme/Globex.Mdp3.Sbe.v1.12/RequestAck.pcap"):
            for message in payloads.messages(payload, 14, 2, "little", 14):
                parsed += 1
                checked += self.parse(PARSER_SERVERTCPPACKET, "serverTcpPacket", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_securitylistrequest(self):
        values = canonical.load(VALUES, "securitylistrequest.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cme/Globex.Mdp3.Sbe.v1.12/SecurityListRequest.pcap"):
            for message in payloads.messages(payload, 14, 2, "little", 14):
                parsed += 1
                checked += self.parse(PARSER_CLIENTTCPPACKET, "clientTcpPacket", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_securitystatus(self):
        values = canonical.load(VALUES, "securitystatus.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cme/Globex.Mdp3.Sbe.v1.12/SecurityStatus.pcap"):
            for message in payloads.messages(payload, 14, 2, "little", 14):
                parsed += 1
                checked += self.parse(PARSER_SERVERTCPPACKET, "serverTcpPacket", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_securitystatusrequest(self):
        values = canonical.load(VALUES, "securitystatusrequest.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cme/Globex.Mdp3.Sbe.v1.12/SecurityStatusRequest.pcap"):
            for message in payloads.messages(payload, 14, 2, "little", 14):
                parsed += 1
                checked += self.parse(PARSER_CLIENTTCPPACKET, "clientTcpPacket", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_snapshotfullrefreshtcplongqty(self):
        values = canonical.load(VALUES, "snapshotfullrefreshtcplongqty.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cme/Globex.Mdp3.Sbe.v1.12/SnapshotFullRefreshTcpLongQty.pcap"):
            for message in payloads.messages(payload, 14, 2, "little", 14):
                parsed += 1
                checked += self.parse(PARSER_SERVERTCPPACKET, "serverTcpPacket", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_subscriberheartbeat(self):
        values = canonical.load(VALUES, "subscriberheartbeat.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cme/Globex.Mdp3.Sbe.v1.12/SubscriberHeartbeat.pcap"):
            for message in payloads.messages(payload, 14, 2, "little", 14):
                parsed += 1
                checked += self.parse(PARSER_CLIENTTCPPACKET, "clientTcpPacket", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")


if __name__ == "__main__":
    unittest.main()
