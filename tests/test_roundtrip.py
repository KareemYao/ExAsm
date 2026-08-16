import pathlib
import sys
import unittest

REPO = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "convert_tool"))

import asm_to_intel
import intel2exasm

CORPUS = REPO / "tests" / "corpus" / "roundtrip.asm"
CORPUS_DIALECT = REPO / "tests" / "corpus" / "roundtrip.exasm"


class TestRoundTrip(unittest.TestCase):
    def test_intel_exasm_intel(self):
        src = CORPUS.read_text(encoding="utf-8")
        exasm = intel2exasm.convert_file(src)
        back = asm_to_intel.convert_file(exasm)
        self.assertEqual(src.splitlines(), back.splitlines())

    def test_dialect_intel_dialect(self):
        src = CORPUS_DIALECT.read_text(encoding="utf-8")
        intel = asm_to_intel.convert_file(src)
        back = intel2exasm.convert_file(intel)
        self.assertEqual(src.splitlines(), back.splitlines())

    def test_r8_r15_bit_width_roundtrip(self):
        for n in range(8, 16):
            for suffix in ("", "b", "w", "d"):
                with self.subTest(reg=f"r{n}{suffix}"):
                    src = f"mov    r{n}{suffix}, 0"
                    back = asm_to_intel.convert_file(intel2exasm.convert_file(src))
                    self.assertEqual(src.splitlines(), back.splitlines())

    def test_line_number_stripping(self):
        self.assertEqual(
            asm_to_intel.convert_line("  12 mov    rax, 8"),
            "mov    rax, 8",
        )

    def test_objdump_excerpt(self):
        src = (REPO / "tests" / "corpus" / "objdump_excerpt.asm").read_text(encoding="utf-8")
        expected = (REPO / "tests" / "corpus" / "objdump_excerpt.expected.exasm").read_text(encoding="utf-8")
        self.assertEqual(
            intel2exasm.convert_file(src).splitlines(),
            expected.splitlines(),
        )

    def test_dialect_side_one_way(self):
        cases = {
            "++              Accumulator": "inc    rax",
            "--              Accumulator": "dec    rax",
            "add_with        Accumulator, 8": "add    rax, 8",
            "exclusive_or    Ex_Accumulator, Ex_Base": "xor    eax, ebx",
        }
        for ex, expected in cases.items():
            with self.subTest(ex=ex):
                self.assertEqual(asm_to_intel.convert_line(ex), expected)


if __name__ == "__main__":
    unittest.main()
