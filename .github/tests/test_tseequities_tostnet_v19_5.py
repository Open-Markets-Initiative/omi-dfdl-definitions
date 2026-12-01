# Generated Dfdl definition tests: daffodil parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import payloads

SCHEMA = "jpx/tseequities/tostnet/TseEquities_ToSTNeT_v19_5.dfdl.xsd"
PARSER = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "tseequities_tostnet_v19_5.parser")
DAFFODIL = os.environ.get("DAFFODIL", "daffodil")


class TseequitiesTostnetV195Tests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        subprocess.run([DAFFODIL, "save-parser", "-s", SCHEMA, "-r", "packet", PARSER], check=True)

    def test_controlmessage(self):
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.ToSTNeT.Flex.v19.5/ControlMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_tostnetbyissueinformationmessage(self):
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.ToSTNeT.Flex.v19.5/ToSTNeTByIssueInformationMessage.pcap"):
            data = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), "payload.bin")
            with open(data, "wb") as handle:
                handle.write(payload)
            result = subprocess.run([DAFFODIL, "parse", "-P", PARSER, data], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())


if __name__ == "__main__":
    unittest.main()
