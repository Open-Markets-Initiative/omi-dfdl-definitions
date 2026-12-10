# Generated Dfdl definition tests: daffodil parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import canonical
import payloads

SCHEMA = "nyse/nyseequities/integratedfeedretransmission/NyseEquities_IntegratedFeedRetransmission_v2_5_g.dfdl.xsd"
VALUES = ".github/tests/values/nyseequities_integratedfeedretransmission_v2_5_g"
MAP = canonical.load(VALUES, "map.json")
PARSER = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "nyseequities_integratedfeedretransmission_v2_5_g.parser")
DAFFODIL = os.environ.get("DAFFODIL", "daffodil")


class NyseequitiesIntegratedfeedretransmissionV25GTests(unittest.TestCase):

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
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.IntegratedFeedRetransmission.Pillar.v2.5.g/AddOrderMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_crosstrademessage(self):
        values = canonical.load(VALUES, "crosstrademessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.IntegratedFeedRetransmission.Pillar.v2.5.g/CrossTradeMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_deleteordermessage(self):
        values = canonical.load(VALUES, "deleteordermessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.IntegratedFeedRetransmission.Pillar.v2.5.g/DeleteOrderMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_imbalancemessage(self):
        values = canonical.load(VALUES, "imbalancemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.IntegratedFeedRetransmission.Pillar.v2.5.g/ImbalanceMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_messageunavailablemessage(self):
        values = canonical.load(VALUES, "messageunavailablemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.IntegratedFeedRetransmission.Pillar.v2.5.g/MessageUnavailableMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_modifyordermessage(self):
        values = canonical.load(VALUES, "modifyordermessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.IntegratedFeedRetransmission.Pillar.v2.5.g/ModifyOrderMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_nondisplayedtrademessage(self):
        values = canonical.load(VALUES, "nondisplayedtrademessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.IntegratedFeedRetransmission.Pillar.v2.5.g/NonDisplayedTradeMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_orderexecutionmessage(self):
        values = canonical.load(VALUES, "orderexecutionmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.IntegratedFeedRetransmission.Pillar.v2.5.g/OrderExecutionMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_replaceordermessage(self):
        values = canonical.load(VALUES, "replaceordermessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.IntegratedFeedRetransmission.Pillar.v2.5.g/ReplaceOrderMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_retailpriceimprovementmessage(self):
        values = canonical.load(VALUES, "retailpriceimprovementmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.IntegratedFeedRetransmission.Pillar.v2.5.g/RetailPriceImprovementMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_securitystatusmessage(self):
        values = canonical.load(VALUES, "securitystatusmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.IntegratedFeedRetransmission.Pillar.v2.5.g/SecurityStatusMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_sequencenumberresetmessage(self):
        values = canonical.load(VALUES, "sequencenumberresetmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.IntegratedFeedRetransmission.Pillar.v2.5.g/SequenceNumberResetMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_sourcetimereferencemessage(self):
        values = canonical.load(VALUES, "sourcetimereferencemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.IntegratedFeedRetransmission.Pillar.v2.5.g/SourceTimeReferenceMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_symbolclearmessage(self):
        values = canonical.load(VALUES, "symbolclearmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.IntegratedFeedRetransmission.Pillar.v2.5.g/SymbolClearMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_symbolindexmappingmessage(self):
        values = canonical.load(VALUES, "symbolindexmappingmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nyse/NyseEquities.IntegratedFeedRetransmission.Pillar.v2.5.g/SymbolIndexMappingMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")


if __name__ == "__main__":
    unittest.main()
