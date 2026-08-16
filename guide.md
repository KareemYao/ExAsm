# ExAsm 操作数顺序与使用指南

记录 ExAsm 方言的操作数顺序约定与转换器实现规则，供方言编写与工具开发参考。
词汇命名规则见设计稿 `exasm 语义化 x86 汇编方言 — 命名规范`。

## 一、操作数顺序约定

ExAsm 按指令类别采用**两种**操作数顺序：

### 1. 算术 / 逻辑 / 比较类：目标在左（左结合）

`dest, src`，与 Intel 语法一致。

适用指令：`add` `subtract` `multiply` `divide` `add_with_carry` `subtract_with_borrow` `multiply_signed` `divide_signed` `increment` `decrement` `negate` `not` `and` `or` `xor` `compare` `test_bitwise_and`，以及移位/旋转族（`shift_left` `shift_right` `shift_right_arithmetic` `rotate_left` `rotate_right` `rotate_left_with_carry` `rotate_right_with_carry`）。

```
add Accumulator, 8                    ; 等价于 Intel: add rax, 8
compare Accumulator, 0                ; 等价于 Intel: cmp rax, 0
shift_left Ex_Accumulator, 1          ; 等价于 Intel: shl eax, 1
```

### 2. 传送族：源在前（"move A to B" 直觉）

`src, dest`，与 Intel 语法相反（Intel 为 `mov DEST, SRC`）。

适用指令：`move` `move_with_0_extend` `move_with_sign_extend` `move_with_sign_extend_32b_to_64b`（及设计稿 3.2 的位宽变体）`load_effective_address`。

```
move [Stack_ptr], Accumulator                       ; move A to B：把 [rsp] 的值搬到 rax
move_with_0_extend Base_8bit, Ex_Accumulator        ; movzx eax, bl
move_with_sign_extend Counter_16bit, Accumulator    ; movsx rax, cx
load_effective_address [Base_ptr+8], Accumulator    ; lea rax, [rbp+8]
move 42, [Base]                                     ; mov [rbx], 42：把 42 存入 [rbx]
```

要点：

- `load_effective_address` 的**对象是地址表达式**（内存操作数），因此地址在前。
- 内存操作数 `[base + index*scale + disp]` 内部不含逗号，按顶层逗号分割安全。
- 单操作数指令不受影响。

### 3. 顺序无关

`exchange`（`xchg`）两操作数对称，顺序无关。

## 二、转换器实现规则

- `intel2exasm.py`：Intel（目标在前）→ 方言（源在前），对传送族交换前两个操作数。
- `asm_to_intel.py`：方言（源在前）→ Intel（目标在前），反向交换。
- 两向都交换 ⇒ 往返无损（逐字节一致）。
- 归属判断：方言助记符**以 `move` 开头**或等于 `load_effective_address` ⇒ 传送族。

## 三、与 Intel/NASM 对照速查

| Intel | ExAsm |
|---|---|
| `mov rax, [rsp]` | `move [Stack_ptr], Accumulator` |
| `movzx eax, bl` | `move_with_0_extend Base_8bit, Ex_Accumulator` |
| `movsx rax, cx` | `move_with_sign_extend Counter_16bit, Accumulator` |
| `movsxd rax, eax` | `move_with_sign_extend_32b_to_64b Ex_Accumulator, Accumulator` |
| `lea rax, [rbp+8]` | `load_effective_address [Base_ptr+8], Accumulator` |
| `add rax, 8` | `add Accumulator, 8` |
| `shl eax, 1` | `shift_left Ex_Accumulator, 1` |
| `cmp rax, 0` | `compare Accumulator, 0` |

## 四、新增指令时的归类判断

1. 是否为传送语义（"把 X 传/搬到 Y"）？是 → 传送族，源在前。
2. 否则是否为算术/逻辑/比较语义？是 → 目标在左。
3. 操作数对称或单操作数 → 顺序无关。

## 五、objdump 符号（Unix ELF 与 Windows PE 通用）

反汇编产物中的 `<...>` 符号原样保留，不做语义化：

- 标签定义：`<main>:`、`<.plt>:`、`<__libc_start_main@plt>:`
- 引用 / 偏移：`<main+0x3f>`、`<_start+0xe>`、`call <add>`

转换器对 `<...>` 区间做占位符保护，避免替换误伤符号名（如 `<ret>` 不被替换为 `<return>`）；objdump 的 `...` 省略标记行原样透传。Vim 高亮：定义归 `exasmLabel`，引用归 `exasmObjdumpRef`（均链接 `Label`）。

