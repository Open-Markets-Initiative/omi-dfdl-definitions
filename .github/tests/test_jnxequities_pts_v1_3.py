# Generated Dfdl definition tests: daffodil parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import canonical
import payloads

SCHEMA = "jnx/jnxequities/pts/JnxEquities_Pts_v1_3.dfdl.xsd"
VALUES = ".github/tests/values/jnxequities_pts_v1_3"
MAP = canonical.load(VALUES, "map.json")
PARSER_CLIENTPACKET = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "jnxequities_pts_v1_3_clientpacket.parser")
PARSER_SERVERPACKET = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "jnxequities_pts_v1_3_serverpacket.parser")
DAFFODIL = os.environ.get("DAFFODIL", "daffodil")


class JnxequitiesPtsV13Tests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        subprocess.run([DAFFODIL, "save-parser", "-s", SCHEMA, "-r", "clientPacket", PARSER_CLIENTPACKET], check=True)
        subprocess.run([DAFFODIL, "save-parser", "-s", SCHEMA, "-r", "serverPacket", PARSER_SERVERPACKET], check=True)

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

    def test_loginacceptedpacket(self):
        values = canonical.load(VALUES, "loginacceptedpacket.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jnx/JnxEquities.Pts.Glimpse.v1.3/LoginAcceptedPacket.pcap"):
            for message in payloads.messages(payload, 0, 2, "big", 2):
                parsed += 1
                checked += self.parse(PARSER_SERVERPACKET, "serverPacket", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_loginrequestpacket(self):
        values = canonical.load(VALUES, "loginrequestpacket.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jnx/JnxEquities.Pts.Glimpse.v1.3/LoginRequestPacket.pcap"):
            for message in payloads.messages(payload, 0, 2, "big", 2):
                parsed += 1
                checked += self.parse(PARSER_CLIENTPACKET, "clientPacket", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_orderbookdirectorymessage(self):
        values = canonical.load(VALUES, "orderbookdirectorymessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jnx/JnxEquities.Pts.Glimpse.v1.3/OrderbookDirectoryMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "big", 2):
                parsed += 1
                checked += self.parse(PARSER_SERVERPACKET, "serverPacket", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_priceticksizemessage(self):
        values = canonical.load(VALUES, "priceticksizemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jnx/JnxEquities.Pts.Glimpse.v1.3/PriceTickSizeMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "big", 2):
                parsed += 1
                checked += self.parse(PARSER_SERVERPACKET, "serverPacket", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_secondsmessage(self):
        values = canonical.load(VALUES, "secondsmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jnx/JnxEquities.Pts.Glimpse.v1.3/SecondsMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "big", 2):
                parsed += 1
                checked += self.parse(PARSER_SERVERPACKET, "serverPacket", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_systemeventmessage(self):
        values = canonical.load(VALUES, "systemeventmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jnx/JnxEquities.Pts.Glimpse.v1.3/SystemEventMessage.pcap"):
            for message in payloads.messages(payload, 0, 2, "big", 2):
                parsed += 1
                checked += self.parse(PARSER_SERVERPACKET, "serverPacket", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")


if __name__ == "__main__":
    unittest.main()
