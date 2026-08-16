#!/usr/bin/env python3
"""
asm_to_intel.py - 将 exasm 源码转为 Intel 语法（NASM 风格），助记符左对齐 7 列。
用法:
    python ex2intel.py input.exasm              # 输出到终端
    python ex2intel.py input.exasm output.asm   # 输出到文件
"""

import re
import sys

# ---------- 映射表 ----------
INSTR_MAP = {
    'add': 'add', 
    'subtract': 'sub', 
    'multiply': 'mul',
    'divide': 'div',
    'increment': 'inc', 
    'decrement': 'dec', 

    'add_with': 'add', 
    'subtract_with': 'sub', 
    'multiply_with': 'mul',
    'divide_with': 'div', 
    
    'move': 'mov', 
    'compare': 'cmp', 
    'return': 'ret', 
    'call': 'call',
    'push': 'push', 
    'pop': 'pop', 
    'nop': 'nop', 
    'syscall': 'syscall',
    
    'not': 'not', 
    'negate': 'neg',
    'and': 'and', 
    'or': 'or', 
    'xor': 'xor', 
    'exclusive_or': 'xor',
    
    'and_with': 'and', 
    'or_with': 'or', 
    'xor_with': 'xor',
    'exclusive_or_with': 'xor',

    'add_with_carry': 'adc',
    'subtract_with_borrow': 'sbb',
    'multiply_signed': 'imul',
    'divide_signed': 'idiv',
    'shift_left': 'shl', 'shift_right': 'shr',
    'shift_right_arithmetic': 'sar',
    'rotate_left': 'rol', 'rotate_right': 'ror',
    'rotate_left_with_carry': 'rcl', 'rotate_right_with_carry': 'rcr',
    'sign_extend_8b_to_16b': 'cbw', 'sign_extend_16b_to_32b': 'cwde',
    'sign_extend_32b_to_64b': 'cdqe',
    'sign_extend_dividend_16b_to_32b': 'cwd',
    'sign_extend_dividend_32b_to_64b': 'cdq',
    'sign_extend_dividend_64b_to_128b': 'cqo',
    'leave': 'leave', 'enter': 'enter', 'loop': 'loop',
    'loop_if_not_equal': 'loopne', 'loop_if_equal': 'loope',
    'jump_if_counter_zero': 'jrcxz',
    'exchange': 'xchg',
	 
    'load_effective_address': 'lea',
    'test_bitwise_and': 'test', 
    'cpu_id': 'cpuid', 
    'interrupt': 'int',
   
    # 跳转指令 (jump_*)
    'jump': 'jmp',
  	# 条件跳转（仅 jump_if_*）
    'jump_if_equal': 'je',
    'jump_if_not_equal': 'jne',
    'jump_if_greater': 'jg',
    'jump_if_less': 'jl',
    'jump_if_greater_or_equal': 'jge',
    'jump_if_less_or_equal': 'jle',
    'jump_if_above': 'ja',
    'jump_if_above_or_equal': 'jae',
    'jump_if_below': 'jb',
    'jump_if_below_or_equal': 'jbe',
    'jump_if_carry': 'jc',
    'jump_if_not_carry': 'jnc',
    'jump_if_zero': 'jz',
    'jump_if_not_zero': 'jnz',
    'jump_if_overflow': 'jo',
    'jump_if_not_overflow': 'jno',
    'jump_if_sign': 'js',
    'jump_if_not_sign': 'jns',
    'jump_if_parity': 'jp',
    'jump_if_not_parity': 'jnp',
}

REG_MAP = {
    'Accumulator': 'rax', 'Base': 'rbx', 'Counter': 'rcx', 'Data': 'rdx',
    'Source_Index': 'rsi', 'Dest_Index': 'rdi', 'Stack_ptr': 'rsp',
    'Base_ptr': 'rbp', 'Instruction_ptr': 'rip', 'Flags': 'rflags',
    'Ex_Accumulator': 'eax', 'Ex_Base': 'ebx', 'Ex_Counter': 'ecx',
    'Ex_Data': 'edx', 'Ex_Source_Index': 'esi', 'Ex_Dest_Index': 'edi',
    'Ex_Stack_ptr': 'esp', 'Ex_Base_ptr': 'ebp', 'Ex_Inst_ptr': 'eip',
    'Ex_Flags': 'eflags', 'Code_Segment': 'cs', 'Data_Segment': 'ds',
    'Stack_Segment': 'ss', 'Extra_Segment': 'es', 'F_Segment': 'fs',
    'G_Segment': 'gs',
    'Accumulator_8bit': 'al', 'Base_8bit': 'bl', 'Counter_8bit': 'cl',
    'Data_8bit': 'dl', 'Source_Index_8bit': 'sil', 'Dest_Index_8bit': 'dil',
    'Stack_ptr_8bit': 'spl', 'Base_ptr_8bit': 'bpl',
    'Accumulator_high_8bit': 'ah', 'Base_high_8bit': 'bh',
    'Counter_high_8bit': 'ch', 'Data_high_8bit': 'dh',
    'Accumulator_16bit': 'ax', 'Base_16bit': 'bx', 'Counter_16bit': 'cx',
    'Data_16bit': 'dx', 'Source_Index_16bit': 'si', 'Dest_Index_16bit': 'di',
    'Stack_ptr_16bit': 'sp', 'Base_ptr_16bit': 'bp',
    'Instruction_ptr_16bit': 'ip',
}

# 特殊扩展移动指令（正则）
SPECIAL_MOV = [
    (r'\bmove_with_sign_extend_32b_to_64b\b', 'movsxd'),
    (r'\bmove_with_0_extend(?:_\d+b_to_\d+b)?\b', 'movzx'),
    (r'\bmove_with_sign_extend(?:_\d+b_to_\d+b)?\b', 'movsx'),
]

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

def convert_line(line):
    """转换单行，并应用助记符左对齐（7格）"""
    # 先剥离行首行号（如果有）
    line = re.sub(r'^\s*\d+\s+', '', line)

    # 分离注释
    if ';' in line:
        code, comment = line.split(';', 1)
        comment = ';' + comment
    else:
        code, comment = line, ''

    # 记录原始助记符以判断 move 族（方言：源在前）
    m_move = re.match(r'^(\s*)([A-Za-z_][A-Za-z0-9_]*)(\s*)(.*)$', code)
    is_move = bool(m_move) and (
        m_move.group(2).startswith('move') or m_move.group(2) == 'load_effective_address'
    )

    # ---- 替换特殊移动指令 ----
    code, spans = protect_angle(code)
    for pattern, repl in SPECIAL_MOV:
        code = re.sub(pattern, repl, code)

    # ---- 替换普通助记符（按长度降序） ----
    for old, new in sorted(INSTR_MAP.items(), key=lambda x: -len(x[0])):
        code = re.sub(r'\b' + re.escape(old) + r'\b', new, code)

    # ---- 替换寄存器 ----
    for old, new in sorted(REG_MAP.items(), key=lambda x: -len(x[0])):
        code = re.sub(r'\b' + re.escape(old) + r'\b', new, code)
    code = restore_angle(code, spans)

    # ---- 处理 ++ 和 -- ----
    code = re.sub(r'\+\+', 'inc', code)
    code = re.sub(r'--', 'dec', code)

    # ---- R8-R15 位宽后缀 ----
    def r_suffix(m):
        num = m.group(1)
        bits = m.group(2)
        suffix = {'8': 'b', '16': 'w', '32': 'd'}.get(bits, '')
        return f'r{num}{suffix}'
    code = re.sub(r'\br([1][0-5]|[8-9])_(8|16|32)bit\b', r_suffix, code)
    code = re.sub(r'\b(R|r)([1][0-5]|[8-9])\b', r'r\2', code)

    # ---- move 族：方言源在前 → Intel 目标在前，交换操作数 ----
    if is_move:
        m2 = re.match(r'^(\s*)([A-Za-z_][A-Za-z0-9_]*)(\s*)(.*)$', code)
        if m2 and ',' in m2.group(4):
            src, dst = m2.group(4).split(',', 1)
            code = m2.group(1) + m2.group(2) + m2.group(3) + dst.strip() + ', ' + src.strip()

    # ---- 组装 ----
    full = code.rstrip()
    if comment:
        full = (full + ' ' + comment) if full else comment

    # ---- 对齐助记符（仅对非注释、非标签的行） ----
    if full and not full.lstrip().startswith(';') and not full.lstrip().endswith(':'):
        m = re.match(r'^(\s*)([A-Za-z_][A-Za-z0-9_]*)(\s+)(.*)$', full)
        if m:
            indent, mnemonic, spaces, rest = m.groups()
            # 左对齐，宽度7（包含助记符本身）
            if len(mnemonic) >= 7:
                full = (mnemonic + ' ' + rest) if rest else mnemonic
            else:
                full = mnemonic.ljust(7) + rest

    return full

def convert_file(content):
    lines = content.splitlines()
    out_lines = [convert_line(line) for line in lines]
    return '\n'.join(out_lines)

def main():
    if len(sys.argv) < 2:
        print("用法: python ex2intel.py 输入文件 [输出文件]")
        print("  若省略输出文件，结果将打印到标准输出。")
        sys.exit(1)

    infile = sys.argv[1]
    outfile = sys.argv[2] if len(sys.argv) > 2 else None

    try:
        with open(infile, 'r', encoding='utf-8') as f:
            src = f.read()
    except FileNotFoundError:
        print(f"错误：文件 '{infile}' 不存在", file=sys.stderr)
        sys.exit(1)

    result = convert_file(src)

    if outfile:
        with open(outfile, 'w', encoding='utf-8') as f:
            f.write(result)
            print(f"转换完成，已写入 '{outfile}'")
    else:
        print(result)

if __name__ == '__main__':
    main()

