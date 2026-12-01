# Generated Dfdl definition tests: daffodil parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import payloads

SCHEMA = "jpx/tseequities/indexstatistics/TseEquities_IndexStatistics_v19_5.dfdl.xsd"
PARSER = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "tseequities_indexstatistics_v19_5.parser")
DAFFODIL = os.environ.get("DAFFODIL", "daffodil")


class TseequitiesIndexstatisticsV195Tests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        subprocess.run([DAFFODIL, "save-parser", "-s", SCHEMA, "-r", "packet", PARSER], check=True)

    def test_controlmessage(self):
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/ControlMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_estimatedtotaltradingvolumemessage(self):
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/EstimatedTotalTradingVolumeMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_estimatedtotalturnovermessage(self):
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/EstimatedTotalTurnoverMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_indexopenhighlowandclosingpricesmessage(self):
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/IndexOpenHighLowAndClosingPricesMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_japaneseyencbindicatormessage(self):
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/JapaneseYenCbIndicatorMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_marketvaluemessage(self):
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/MarketValueMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_numberofgainersdeclinersmessage(self):
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/NumberOfGainersDeclinersMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_rankingbynetchangeratemessage(self):
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/RankingByNetChangeRateMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_rankingbytradingvolumemessage(self):
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/RankingByTradingVolumeMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_rankingbyturnovermessage(self):
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/RankingByTurnoverMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_simplestockpriceaveragebyindustrymessage(self):
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/SimpleStockPriceAverageByIndustryMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_simplestockpriceaveragemessage(self):
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/SimpleStockPriceAverageMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_simpleyieldmessage(self):
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/SimpleYieldMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_vwapbymarketmessage(self):
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/VwapByMarketMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_weightedstockpriceaveragemessage(self):
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/WeightedStockPriceAverageMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_weightedyieldmessage(self):
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/WeightedYieldMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())


if __name__ == "__main__":
    unittest.main()
