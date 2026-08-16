import pathlib
import re
import sys
import unittest

REPO = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "convert_tool"))

import asm_to_intel
import intel2exasm

DEMO = REPO / "tst" / "demo.asm"
MAIN = REPO / "tst" / "main.asm"


def normalize(text):
    out = []
    for line in text.splitlines():
        s = line.strip()
        if not s or "file format" in s:
            continue
        s = re.sub(r"\s*,\s*", ",", s)
        s = re.sub(r"\s+", " ", s)
        out.append(s)
    return out


class TestObjdumpPipeline(unittest.TestCase):
    def test_demo_roundtrip_semantically(self):
        src = DEMO.read_text(encoding="utf-8")
        exasm = intel2exasm.convert_file(src)
        back = asm_to_intel.convert_file(exasm)
        self.assertEqual(normalize(src), normalize(back))

    def test_main_roundtrip_semantically(self):
        src = MAIN.read_text(encoding="utf-8")
        exasm = intel2exasm.convert_file(src)
        back = asm_to_intel.convert_file(exasm)
        self.assertEqual(normalize(src), normalize(back))


if __name__ == "__main__":
    unittest.main()
