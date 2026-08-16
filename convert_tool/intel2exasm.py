#!/usr/bin/env python3

"""
intel2exasm.py - 将 Intel 汇编转为 exasm，标签顶格，指令缩进4格，助记符左对齐36列。
"""

import re
import sys

# ---------- 映射表 ----------
INSTR_REV_MAP = {
    'mov': 'move', 'add': 'add', 'sub': 'subtract', 'mul': 'multiply',
    'div': 'divide', 'cmp': 'compare', 'ret': 'return', 'call': 'call',
    'push': 'push', 'pop': 'pop', 'nop': 'nop', 'syscall': 'syscall',
    'inc': 'increment', 'dec': 'decrement', 'not': 'not', 'neg': 'negate',
    'and': 'and', 'or': 'or', 'xor': 'xor', 'adc': 'add_with_carry',
    'sbb': 'subtract_with_borrow', 'imul': 'multiply_signed',
    'idiv': 'divide_signed',
    'shl': 'shift_left', 'shr': 'shift_right', 'sar': 'shift_right_arithmetic',
    'rol': 'rotate_left', 'ror': 'rotate_right',
    'rcl': 'rotate_left_with_carry', 'rcr': 'rotate_right_with_carry',
    'cbw': 'sign_extend_8b_to_16b', 'cwde': 'sign_extend_16b_to_32b',
    'cdqe': 'sign_extend_32b_to_64b',
    'cwd': 'sign_extend_dividend_16b_to_32b',
    'cdq': 'sign_extend_dividend_32b_to_64b',
    'cqo': 'sign_extend_dividend_64b_to_128b',
    'leave': 'leave', 'enter': 'enter', 'loop': 'loop',
    'loopne': 'loop_if_not_equal', 'loope': 'loop_if_equal',
    'jrcxz': 'jump_if_counter_zero', 'jecxz': 'jump_if_counter_zero',
    'jcxz': 'jump_if_counter_zero',
    'xchg': 'exchange',
    'lea': 'load_effective_address', 'test': 'test_bitwise_and',
    'cpuid': 'cpu_id', 'int': 'interrupt',
    'jmp': 'jump', 'je': 'jump_if_equal', 'jne': 'jump_if_not_equal',
    'jg': 'jump_if_greater', 'jl': 'jump_if_less', 'jge': 'jump_if_greater_or_equal',
    'jle': 'jump_if_less_or_equal', 'ja': 'jump_if_above', 'jae': 'jump_if_above_or_equal',
    'jb': 'jump_if_below', 'jbe': 'jump_if_below_or_equal', 'jc': 'jump_if_carry',
    'jnc': 'jump_if_not_carry', 'jz': 'jump_if_zero', 'jnz': 'jump_if_not_zero',
    'jo': 'jump_if_overflow', 'jno': 'jump_if_not_overflow',
    'js': 'jump_if_sign', 'jns': 'jump_if_not_sign',
    'jp': 'jump_if_parity', 'jnp': 'jump_if_not_parity',
}

SPECIAL_INSTR = {'movzx': 'move_with_0_extend', 'movsx': 'move_with_sign_extend',
                 'movsxd': 'move_with_sign_extend_32b_to_64b'}

REG_REV_MAP = {
    'rax': 'Accumulator', 'rbx': 'Base', 'rcx': 'Counter', 'rdx': 'Data',
    'rsi': 'Source_Index', 'rdi': 'Dest_Index', 'rsp': 'Stack_ptr',
    'rbp': 'Base_ptr', 'rip': 'Instruction_ptr', 'rflags': 'Flags',
    'eax': 'Ex_Accumulator', 'ebx': 'Ex_Base', 'ecx': 'Ex_Counter',
    'edx': 'Ex_Data', 'esi': 'Ex_Source_Index', 'edi': 'Ex_Dest_Index',
    'esp': 'Ex_Stack_ptr', 'ebp': 'Ex_Base_ptr', 'eip': 'Ex_Inst_ptr',
    'eflags': 'Ex_Flags', 'cs': 'Code_Segment', 'ds': 'Data_Segment',
    'ss': 'Stack_Segment', 'es': 'Extra_Segment', 'fs': 'F_Segment',
    'gs': 'G_Segment',
    'al': 'Accumulator_8bit', 'bl': 'Base_8bit', 'cl': 'Counter_8bit',
    'dl': 'Data_8bit', 'sil': 'Source_Index_8bit', 'dil': 'Dest_Index_8bit',
    'spl': 'Stack_ptr_8bit', 'bpl': 'Base_ptr_8bit',
    'ah': 'Accumulator_high_8bit', 'bh': 'Base_high_8bit',
    'ch': 'Counter_high_8bit', 'dh': 'Data_high_8bit',
    'ax': 'Accumulator_16bit', 'bx': 'Base_16bit', 'cx': 'Counter_16bit',
    'dx': 'Data_16bit', 'si': 'Source_Index_16bit', 'di': 'Dest_Index_16bit',
    'sp': 'Stack_ptr_16bit', 'bp': 'Base_ptr_16bit',
    'ip': 'Instruction_ptr_16bit',
}
REG_REV_SORTED = sorted(REG_REV_MAP.items(), key=lambda x: -len(x[0]))

def replace_regs(text):
    for intel_reg, ex_reg in REG_REV_SORTED:
        text = re.sub(r'\b' + re.escape(intel_reg) + r'\b', ex_reg, text)
    return text

def replace_instr(text):
    for intel_instr, ex_instr in sorted(INSTR_REV_MAP.items(), key=lambda x: -len(x[0])):
        text = re.sub(r'\b' + re.escape(intel_instr) + r'\b', ex_instr, text)
    return text

def replace_special(text):
    for intel_instr, ex_instr in SPECIAL_INSTR.items():
        text = re.sub(r'\b' + re.escape(intel_instr) + r'\b', ex_instr, text)
    def r_suffix_rev(m):
        num, suffix = m.group(1), m.group(2)
        bit_map = {'b':'8','w':'16','d':'32'}
        bit = bit_map.get(suffix, '')
        return f'r{num}_{bit}bit' if bit else f'r{num}'
    text = re.sub(r'\br([1][0-5]|[8-9])([bwd])\b', r_suffix_rev, text)
    return text

def protect_angle(text):
    """用占位符屏蔽 <...> 符号区间，避免助记符/寄存器替换误伤 objdump 符号名。"""
    spans = []
    def repl(m):
        spans.append(m.group(0))
        return '\x00%d\x00' % (len(spans) - 1)
    return re.sub(r'<[^<>]*>', repl, text), spans

def restore_angle(text, spans):
    for i, s in enumerate(spans):
        text = text.replace('\x00%d\x00' % i, s)
    return text

def format_line(line, current_indent):
    if not line.strip():
        return '', current_indent

    # 分离注释
    if ';' in line:
        code_part, comment = line.split(';', 1)
        comment = ';' + comment
    else:
        code_part, comment = line, ''

    code_stripped = code_part.strip()

    # 纯注释行
    if not code_stripped:
        if comment:
            full = ' ' * current_indent + comment
        else:
            full = ''
        # print(f"[DEBUG] 纯注释: {full!r}")   # 调试
        return full, current_indent

    # 标签行
    if code_stripped.endswith(':'):
        full = code_stripped
        if comment:
            full += ' ' + comment
        # print(f"[DEBUG] 标签行: {full!r}")
        return full, 4

    # objdump 省略标记行（"..."）
    if code_stripped == '...':
        return '...', current_indent

    # 指令行
    code_part, spans = protect_angle(code_part)
    code = replace_special(code_part)
    code = replace_instr(code)
    code = replace_regs(code)
    code = restore_angle(code, spans)
    code = code.strip()

    if not code:
        full = ' ' * current_indent + comment if comment else ''
        return full, current_indent

    m = re.match(r'^([A-Za-z_][A-Za-z0-9_]*)(\s*)(.*)$', code)
    if not m:
        full = ' ' * current_indent + comment if comment else ''
        return full, current_indent

    mnemonic, _, rest = m.groups()
    # move 族：源在前（move A to B），交换前两个操作数
    if (mnemonic.startswith('move') or mnemonic == 'load_effective_address') and ',' in rest:
        dst, src = rest.split(',', 1)
        rest = src.strip() + ', ' + dst.strip()
    mnemonic = mnemonic.ljust(36)
    full = ' ' * current_indent + mnemonic + rest
    if comment:
        full += ' ' + comment
    return full, current_indent

def convert_file(content):
    lines = content.splitlines()
    out_lines = []
    indent = 0
    for line in lines:
        formatted, indent = format_line(line, indent)
        if formatted is not None:
            out_lines.append(formatted)
    return '\n'.join(out_lines)

def main():
    if len(sys.argv) < 2:
        print("用法: python intel2exasm.py 输入文件 [输出文件]")
        sys.exit(1)

    infile = sys.argv[1]
    outfile = sys.argv[2] if len(sys.argv) > 2 else None

    with open(infile, 'r', encoding='utf-8') as f:
        src = f.read()

    result = convert_file(src)

    if outfile:
        with open(outfile, 'w', encoding='utf-8') as f:
            f.write(result)
        print(f"转换完成，已写入 '{outfile}'")
    else:
        print(result)

if __name__ == '__main__':
    main()
