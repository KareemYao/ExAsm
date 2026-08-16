# ExAsm — Semanticized x86 Assembly Dialect

Vim syntax highlighting and bidirectional conversion tools for **ExAsm**, a
semanticized Intel x86 assembly dialect: mnemonics and registers are
full-spelled (`mov` → `move`, `rax` → `Accumulator`). The dialect is specified
in the design doc `ex_asm 语义化 x86 汇编方言 — 命名规范 v1.3.md` (repo root).

## Layout

- `syntax/`, `after/syntax/`, `ftdetect/` — Vim plugin (filetype `exasm`, `*.exasm`)
- `convert_tool/intel2exasm.py` — Intel (NASM) → ExAsm
- `convert_tool/asm_to_intel.py` — ExAsm → Intel (NASM)
- `tst/` — manual fixtures (C → 32-bit ELF → objdump pipeline)
- `tests/` — unit tests (stdlib `unittest`)

## Install

- Unix (incl. Git Bash/WSL): `./sync.sh` → `~/.vim/`
- Windows (PowerShell): `.\sync.ps1` → `$HOME\vimfiles`
- Override target dir with `VIMDIR` (also lets nvim users point at `~/.config/nvim`).

## Usage

```
python convert_tool/intel2exasm.py in.asm [out.exasm]
python convert_tool/asm_to_intel.py in.exasm [out.asm]
```

Omit the output file to print to stdout.

## Format

- Labels flush-left with trailing `:`; instructions indented 4 spaces; mnemonics
  left-aligned to column 36 (ExAsm) / column 7 (Intel).
- Comments start with `;`. `++` / `--` mean `inc` / `dec`.
- Registers: `Accumulator` (rax), `Ex_Accumulator` (eax), `Code_Segment` (cs),
  `r8_32bit` (r8d). See the design doc for the full vocabulary.

## Example

`test.asm` (Intel) converts to `formated.exasm` (ExAsm) via `intel2exasm.py`.

## Tests

```
python -m unittest discover tests
```
