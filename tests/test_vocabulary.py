import pathlib
import re
import shutil
import subprocess
import sys
import unittest

REPO = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "convert_tool"))

import asm_to_intel
import intel2exasm

SYNTAX = (REPO / "syntax" / "exasm.vim").read_text(encoding="utf-8")

KEYWORD_RE = re.compile(r"^\s*syntax keyword (\w+) (.*?)(?:\s+contains=.*)?$")
MATCH_RE = re.compile(r'^\s*syntax match (\w+)\s+"([^"]+)"')
GROUPS = {
    "exasmInstruction", "exasmReg32", "exasmReg64",
    "exasmSegReg32", "exasmSegReg64",
}

# Python 翻译自 syntax/exasm.vim 的 exasmInstructionComplex 正则
# （vim 的 \v 模式：move(_\d+b_to_\d+b)?_?(_with_)?(0|sign)_ext(end)?(_\d+b_to_\d+b)?）
COMPLEX_MOV_RE = re.compile(
    r"move(?:_\d+b_to_\d+b)?_?(?:_with_)?(?:0|sign)_ext(?:end)?(?:_\d+b_to_\d+b)?"
)


def syntax_words():
    words = set()
    for line in SYNTAX.splitlines():
        m = KEYWORD_RE.match(line)
        if m and m.group(1) in GROUPS:
            words.update(m.group(2).split())
    return words


def syntax_matches():
    matches = {}
    for line in SYNTAX.splitlines():
        match = MATCH_RE.match(line)
        if match:
            matches[match.group(1)] = match.group(2)
    return matches


class TestVocabulary(unittest.TestCase):
    def test_register_maps_are_inverses(self):
        self.assertEqual(
            sorted(intel2exasm.REG_REV_MAP.items()),
            sorted((v, k) for k, v in asm_to_intel.REG_MAP.items()),
        )

    def test_dialect_words_covered_by_syntax(self):
        words = syntax_words()
        missing = [
            w for w in set(asm_to_intel.INSTR_MAP) | set(intel2exasm.INSTR_REV_MAP.values())
            if w not in words
        ]
        self.assertEqual(missing, [])

    def test_register_words_covered_by_syntax(self):
        regs = set(intel2exasm.REG_REV_MAP.values()) | set(asm_to_intel.REG_MAP)
        # 8/16 位寄存器由 exasmReg8/exasmReg16 的基名交替 + _Nbit 后缀构成
        bases = set()
        for m in re.finditer(r"syntax match (?:exasmReg8|exasmReg16) \"\\v<\(([^)]+)\)_", SYNTAX):
            bases.update(m.group(1).split("|"))
        missing = []
        for w in regs:
            if w in SYNTAX:
                continue
            mm = re.match(r"^(.+)_(?:8|16)bit$", w)
            if mm and mm.group(1) in bases:
                continue
            missing.append(w)
        self.assertEqual(missing, [])

    @unittest.skipUnless(shutil.which("vim"), "Vim is required")
    def test_r8_r15_register_syntax_matches(self):
        patterns = syntax_matches()
        cases = {
            "exasmRegRxBitSuffix": ("r8_32bit", "r15_8bit"),
            "exasmRegRxDefault": ("r8", "r15"),
        }
        for group, words in cases.items():
            for word in words:
                with self.subTest(group=group, word=word):
                    command = (
                        f"if matchstr('{word}', '{patterns[group]}') !=# '{word}'"
                        " | cquit | endif"
                    )
                    subprocess.run(
                        [shutil.which("vim"), "-Nu", "NONE", "-n", "-es",
                         "-c", command, "-c", "qa!"],
                        check=True,
                    )

    @unittest.skipUnless(shutil.which("vim"), "Vim is required")
    def test_bit_qualifier_highlight(self):
        rtp = str(REPO).replace("\\", "/")
        cases = {
            "Accumulator_8bit": 12,
            "Accumulator_high_8bit": 12,
            "Counter_16bit": 8,
        }
        for line, col in cases.items():
            with self.subTest(line=line):
                subprocess.run(
                    [shutil.which("vim"), "-Nu", "NONE", "-n", "-es",
                     "-c", f"set rtp^={rtp}",
                     "-c", "syntax on",
                     "-c", "new",
                     "-c", f"call setline(1, ['{line}'])",
                     "-c", "set ft=exasm",
                     "-c",
                     f"if synIDattr(synID(1,{col},1),'name') !=# 'exasmBitQualifier' | cquit | endif",
                     "-c", "qa!"],
                    check=True,
                )

    @unittest.skipUnless(shutil.which("vim"), "Vim is required")
    def test_r8_bit_suffix_whole_highlight(self):
        # r8_32bit 整体 Type，不拆位宽后缀
        rtp = str(REPO).replace("\\", "/")
        subprocess.run(
            [shutil.which("vim"), "-Nu", "NONE", "-n", "-es",
             "-c", f"set rtp^={rtp}",
             "-c", "syntax on",
             "-c", "new",
             "-c", "call setline(1, ['r8_32bit'])",
             "-c", "set ft=exasm",
             "-c",
             "if synIDattr(synID(1,3,1),'name') !=# 'exasmRegRxBitSuffix' | cquit | endif",
             "-c", "qa!"],
            check=True,
        )

    @unittest.skipUnless(shutil.which("vim"), "Vim is required")
    def test_objdump_angle_symbols(self):
        # objdump <> 符号（Unix ELF 与 Windows PE 通用）
        cases = {
            r"<[^>]\+>:": ("<add>:", "<.plt>:", "<main>:"),
            r"<[^>]\+>": ("<add>", "<main+0x3f>", "<__libc_start_main@plt>", "<_start+0xe>"),
        }
        for pattern, words in cases.items():
            for word in words:
                with self.subTest(pattern=pattern, word=word):
                    command = (
                        f"if matchstr('{word}', '{pattern}') ==# ''"
                        " | cquit | endif"
                    )
                    subprocess.run(
                        [shutil.which("vim"), "-Nu", "NONE", "-n", "-es",
                         "-c", command, "-c", "qa!"],
                        check=True,
                    )

    def test_dynamic_label_regex(self):
        after = (REPO / "after" / "syntax" / "exasm.vim").read_text(encoding="utf-8")
        m = re.search(r"matchstr\(line, '([^']*)'\)", after)
        self.assertIsNotNone(m)
        pattern = m.group(1).replace(r"\zs", "").replace(r"\ze", "").replace(r"\=", "?")
        rx = re.compile(pattern)
        for ok in (".L1:", "start:", "_start:", "pc.a.test:"):
            self.assertIsNotNone(rx.match(ok), ok)
        for bad in ("1foo:", "  .bad", "no colon"):
            self.assertIsNone(rx.match(bad), bad)

    def test_special_mov_words_covered_by_syntax(self):
        for word in intel2exasm.SPECIAL_INSTR.values():
            self.assertIsNotNone(COMPLEX_MOV_RE.fullmatch(word), word)
        for pattern, _ in asm_to_intel.SPECIAL_MOV:
            matched = [w for w in intel2exasm.SPECIAL_INSTR.values() if re.search(pattern, w)]
            self.assertTrue(matched, pattern)

    def test_special_mov_bijection(self):
        patterns = {repl: pat for pat, repl in asm_to_intel.SPECIAL_MOV}
        for intel_word, dialect_word in intel2exasm.SPECIAL_INSTR.items():
            with self.subTest(intel=intel_word):
                self.assertIn(intel_word, patterns)
                self.assertIsNotNone(re.search(patterns[intel_word], dialect_word))


if __name__ == "__main__":
    unittest.main()
