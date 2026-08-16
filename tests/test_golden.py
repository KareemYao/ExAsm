import pathlib
import re
import sys
import unittest

REPO = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "convert_tool"))

import asm_to_intel
import intel2exasm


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


class TestGolden(unittest.TestCase):
    def test_intel_to_exasm(self):
        src = (REPO / "test.asm").read_text(encoding="utf-8")
        expected = (REPO / "test.exasm").read_text(encoding="utf-8")
        self.assertEqual(
            intel2exasm.convert_file(src).splitlines(),
            expected.splitlines(),
        )

    def test_exasm_to_intel(self):
        src_asm = (REPO / "test.asm").read_text(encoding="utf-8")
        src_exasm = (REPO / "test.exasm").read_text(encoding="utf-8")
        back = asm_to_intel.convert_file(src_exasm)
        self.assertEqual(normalize(src_asm), normalize(back))


if __name__ == "__main__":
    unittest.main()
