# Generated Dfdl definition tests: daffodil parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import canonical
import payloads

SCHEMA = "cboe/bzxequities/binaryorderentry/BzxEquities_BinaryOrderEntry_v2_4_55.dfdl.xsd"
VALUES = ".github/tests/values/bzxequities_binaryorderentry_v2_4_55"
MAP = canonical.load(VALUES, "map.json")
PARSER = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "bzxequities_binaryorderentry_v2_4_55.parser")
DAFFODIL = os.environ.get("DAFFODIL", "daffodil")


class BzxequitiesBinaryorderentryV2455Tests(unittest.TestCase):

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
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/CancelOrderMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_cancelrejectedmessage(self):
        values = canonical.load(VALUES, "cancelrejectedmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/CancelRejectedMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_clientheartbeatmessage(self):
        values = canonical.load(VALUES, "clientheartbeatmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/ClientHeartbeatMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_loginrequestmessage(self):
        values = canonical.load(VALUES, "loginrequestmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/LoginRequestMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_loginresponsemessage(self):
        values = canonical.load(VALUES, "loginresponsemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/LoginResponseMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_logoutmessage(self):
        values = canonical.load(VALUES, "logoutmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/LogoutMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_logoutrequestmessage(self):
        values = canonical.load(VALUES, "logoutrequestmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/LogoutRequestMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_masscancelacknowledgmentmessage(self):
        values = canonical.load(VALUES, "masscancelacknowledgmentmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/MassCancelAcknowledgmentMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_minimalorderacknowledgementmessage(self):
        values = canonical.load(VALUES, "minimalorderacknowledgementmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/MinimalOrderAcknowledgementMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_modifyordermessage(self):
        values = canonical.load(VALUES, "modifyordermessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/ModifyOrderMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_newordermessage(self):
        values = canonical.load(VALUES, "newordermessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/NewOrderMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_orderacknowledgmentmessage(self):
        values = canonical.load(VALUES, "orderacknowledgmentmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/OrderAcknowledgmentMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_ordercancelledmessage(self):
        values = canonical.load(VALUES, "ordercancelledmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/OrderCancelledMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_orderexecutionmessage(self):
        values = canonical.load(VALUES, "orderexecutionmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/OrderExecutionMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_ordermodifiedmessage(self):
        values = canonical.load(VALUES, "ordermodifiedmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/OrderModifiedMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_orderrejectedmessage(self):
        values = canonical.load(VALUES, "orderrejectedmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/OrderRejectedMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_orderrestatedmessage(self):
        values = canonical.load(VALUES, "orderrestatedmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/OrderRestatedMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_purgeordersmessage(self):
        values = canonical.load(VALUES, "purgeordersmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/PurgeOrdersMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_purgerejectedmessage(self):
        values = canonical.load(VALUES, "purgerejectedmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/PurgeRejectedMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_replaycompletemessage(self):
        values = canonical.load(VALUES, "replaycompletemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/ReplayCompleteMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_serverheartbeatmessage(self):
        values = canonical.load(VALUES, "serverheartbeatmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/ServerHeartbeatMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_tradecancelorcorrectmessage(self):
        values = canonical.load(VALUES, "tradecancelorcorrectmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/TradeCancelOrCorrectMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_usermodifyrejectedmessage(self):
        values = canonical.load(VALUES, "usermodifyrejectedmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Cboe/BzxEquities.BinaryOrderEntry.Boe.v2.4.55/UserModifyRejectedMessage.pcap"):
            for message in payloads.messages(payload, 2, 2, "little", 2):
                parsed += 1
                checked += self.parse(PARSER, "packet", message, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")


if __name__ == "__main__":
    unittest.main()
