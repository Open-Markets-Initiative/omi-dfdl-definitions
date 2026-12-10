# Generated Dfdl definition tests: daffodil parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import canonical
import payloads

SCHEMA = "nasdaq/utdf/output/Nasdaq_Utdf_Output_v3_0_c.dfdl.xsd"
VALUES = ".github/tests/values/nasdaq_utdf_output_v3_0_c"
MAP = canonical.load(VALUES, "map.json")
PARSER = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "nasdaq_utdf_output_v3_0_c.parser")
DAFFODIL = os.environ.get("DAFFODIL", "daffodil")


class NasdaqUtdfOutputV30CTests(unittest.TestCase):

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

    def test_auctioncollarmessage(self):
        values = canonical.load(VALUES, "auctioncollarmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/AuctionCollarMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_crosssrotradingactionmessage(self):
        values = canonical.load(VALUES, "crosssrotradingactionmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/CrossSroTradingActionMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_fractionalasoftrademessage(self):
        values = canonical.load(VALUES, "fractionalasoftrademessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/FractionalAsOfTradeMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_fractionaltradecancelerrormessage(self):
        values = canonical.load(VALUES, "fractionaltradecancelerrormessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/FractionalTradeCancelErrorMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_fractionaltradereportmessagelongformmessage(self):
        values = canonical.load(VALUES, "fractionaltradereportmessagelongformmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/FractionalTradeReportMessageLongFormMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_fractionaltradereportmessageshortformmessage(self):
        values = canonical.load(VALUES, "fractionaltradereportmessageshortformmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/FractionalTradeReportMessageShortFormMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_limituplimitdownpricebandmessage(self):
        values = canonical.load(VALUES, "limituplimitdownpricebandmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/LimitUpLimitDownPriceBandMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_marketsessionopenmessage(self):
        values = canonical.load(VALUES, "marketsessionopenmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/MarketSessionOpenMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_regshoshortsalepricetestrestrictedindicatormessage(self):
        values = canonical.load(VALUES, "regshoshortsalepricetestrestrictedindicatormessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/RegShoShortSalePriceTestRestrictedIndicatorMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")


if __name__ == "__main__":
    unittest.main()
