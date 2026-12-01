# Generated Dfdl definition tests: daffodil parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import payloads

SCHEMA = "nasdaq/utdf/output/Nasdaq_Utdf_Output_v3_0_c.dfdl.xsd"
PARSER = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "nasdaq_utdf_output_v3_0_c.parser")
DAFFODIL = os.environ.get("DAFFODIL", "daffodil")


class NasdaqUtdfOutputV30CTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        subprocess.run([DAFFODIL, "save-parser", "-s", SCHEMA, "-r", "packet", PARSER], check=True)

    def test_auctioncollarmessage(self):
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/AuctionCollarMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_crosssrotradingactionmessage(self):
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/CrossSroTradingActionMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_fractionalasoftrademessage(self):
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/FractionalAsOfTradeMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_fractionaltradecancelerrormessage(self):
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/FractionalTradeCancelErrorMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_fractionaltradereportmessagelongformmessage(self):
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/FractionalTradeReportMessageLongFormMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_fractionaltradereportmessageshortformmessage(self):
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/FractionalTradeReportMessageShortFormMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_limituplimitdownpricebandmessage(self):
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/LimitUpLimitDownPriceBandMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_marketsessionopenmessage(self):
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/MarketSessionOpenMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_regshoshortsalepricetestrestrictedindicatormessage(self):
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/RegShoShortSalePriceTestRestrictedIndicatorMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())


if __name__ == "__main__":
    unittest.main()
