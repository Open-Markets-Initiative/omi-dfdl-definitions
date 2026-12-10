# Generated Dfdl definition tests: daffodil parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import canonical
import payloads

SCHEMA = "jpx/tseequities/indexstatistics/TseEquities_IndexStatistics_v19_5.dfdl.xsd"
VALUES = ".github/tests/values/tseequities_indexstatistics_v19_5"
MAP = canonical.load(VALUES, "map.json")
PARSER = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "tseequities_indexstatistics_v19_5.parser")
DAFFODIL = os.environ.get("DAFFODIL", "daffodil")


class TseequitiesIndexstatisticsV195Tests(unittest.TestCase):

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

    def test_controlmessage(self):
        values = canonical.load(VALUES, "controlmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/ControlMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_estimatedtotaltradingvolumemessage(self):
        values = canonical.load(VALUES, "estimatedtotaltradingvolumemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/EstimatedTotalTradingVolumeMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_estimatedtotalturnovermessage(self):
        values = canonical.load(VALUES, "estimatedtotalturnovermessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/EstimatedTotalTurnoverMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_indexopenhighlowandclosingpricesmessage(self):
        values = canonical.load(VALUES, "indexopenhighlowandclosingpricesmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/IndexOpenHighLowAndClosingPricesMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_japaneseyencbindicatormessage(self):
        values = canonical.load(VALUES, "japaneseyencbindicatormessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/JapaneseYenCbIndicatorMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_marketvaluemessage(self):
        values = canonical.load(VALUES, "marketvaluemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/MarketValueMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_numberofgainersdeclinersmessage(self):
        values = canonical.load(VALUES, "numberofgainersdeclinersmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/NumberOfGainersDeclinersMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_rankingbynetchangeratemessage(self):
        values = canonical.load(VALUES, "rankingbynetchangeratemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/RankingByNetChangeRateMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_rankingbytradingvolumemessage(self):
        values = canonical.load(VALUES, "rankingbytradingvolumemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/RankingByTradingVolumeMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_rankingbyturnovermessage(self):
        values = canonical.load(VALUES, "rankingbyturnovermessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/RankingByTurnoverMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_simplestockpriceaveragebyindustrymessage(self):
        values = canonical.load(VALUES, "simplestockpriceaveragebyindustrymessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/SimpleStockPriceAverageByIndustryMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_simplestockpriceaveragemessage(self):
        values = canonical.load(VALUES, "simplestockpriceaveragemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/SimpleStockPriceAverageMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_simpleyieldmessage(self):
        values = canonical.load(VALUES, "simpleyieldmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/SimpleYieldMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_vwapbymarketmessage(self):
        values = canonical.load(VALUES, "vwapbymarketmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/VwapByMarketMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_weightedstockpriceaveragemessage(self):
        values = canonical.load(VALUES, "weightedstockpriceaveragemessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/WeightedStockPriceAverageMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")

    def test_weightedyieldmessage(self):
        values = canonical.load(VALUES, "weightedyieldmessage.json")
        parsed = checked = 0
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/WeightedYieldMessage.pcap"):
            parsed += 1
            checked += self.parse(PARSER, "packet", payload, values)
        self.assertGreater(parsed, 0, "the capture holds nothing this schema parses")
        if values is not None and any("(refused)" not in listed for listed in values.values()):
            self.assertGreater(checked, 0, "no payload parsed is one the model lists values for")


if __name__ == "__main__":
    unittest.main()
