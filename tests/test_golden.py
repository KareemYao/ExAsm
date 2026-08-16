import pathlib
import sys
import unittest

REPO = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "convert_tool"))

import asm_to_intel
import intel2exasm


class TestGolden(unittest.TestCase):
    def test_test_asm_to_formated_exasm(self):
        src = (REPO / "test.asm").read_text(encoding="utf-8")
        expected = (REPO / "formated.exasm").read_text(encoding="utf-8")
        self.assertEqual(
            intel2exasm.convert_file(src).splitlines(),
            expected.splitlines(),
        )

    def test_formated_exasm_to_intel(self):
        src = (REPO / "formated.exasm").read_text(encoding="utf-8")
        expected = [
            "; Intel style",
            "start:",
            "mov    rax, [rsp]",
            "add    rax, 8",
            "sub    rax, 4",
            "mul    rax",
            "cmp    rax, 0",
            "movsx  rax, esp",
            "je     done",
            "call   print",
            "done:",
            "    ret",
        ]
        self.assertEqual(
            asm_to_intel.convert_file(src).splitlines(),
            expected,
        )


if __name__ == "__main__":
    unittest.main()
