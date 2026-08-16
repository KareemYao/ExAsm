下面是我们在整个对话中逐步打磨、最终定稿的 **语义化 x86 汇编方言（.exasm）命名规范**（当前版本 v1.8）。  
这份文档可以直接作为项目基点，用于后续开发 Vim 高亮、双向转换器和 Python 转译器。

---

# .exasm 语义化 x86 汇编方言 — 命名规范 v1.8

## 一、设计原则

| 原则 | 说明 |
|------|------|
| **限定词规则** | 位宽等限定词放在核心名词后：`r8_32bit`；32 位架构寄存器以 `Ex_` 为前缀：`Ex_Accumulator` |
| **`_` 即 “of”** | 下划线连接修饰成分与中心名词，形成名词短语 |
| **非主谓结构** | 所有名称都是名词短语，不构成命题（`Accumulator` 而非 `rax_is_accumulator`） |
| **消灭一切缩写** | 助记符、寄存器名中的缩写一律展开成全拼（唯一例外：`++` / `--` 作为 `inc` / `dec` 的符号别名） |
| **64 位默认不标位宽** | R8‑R15 在 64 位时写作 `r8`，只有非 64 位时加后缀（如 `r8_32bit`） |
| **Intel 风格语法** | 使用 `[base + index*scale + disp]` 形式，无 `%`、`$` 前缀 |

---

## 二、寄存器命名表

### 2.1 32 位通用寄存器（Ex_ 前缀）
| 原生 (Intel) | 方言 |
|--------------|------|
| `EAX` | `Ex_Accumulator` |
| `EBX` | `Ex_Base` |
| `ECX` | `Ex_Counter` |
| `EDX` | `Ex_Data` |
| `ESI` | `Ex_Source_Index` |
| `EDI` | `Ex_Dest_Index` |

### 2.2 32 位指针寄存器
| 原生 | 方言 |
|------|------|
| `ESP` | `Ex_Stack_ptr` |
| `EBP` | `Ex_Base_ptr` |
| `EIP` | `Ex_Inst_ptr` |

### 2.3 64 位通用寄存器

| 原生 | 方言 |
|------|------|
| `RAX` | `Accumulator` |
| `RBX` | `Base` |
| `RCX` | `Counter` |
| `RDX` | `Data` |
| `RSI` | `Source_Index` |
| `RDI` | `Dest_Index` |

### 2.4 64 位指针寄存器
| 原生 | 方言 |
|------|------|
| `RSP` | `Stack_ptr` |
| `RBP` | `Base_ptr` |
| `RIP` | `Instruction_ptr` |

### 2.5 标志寄存器
| 原生 | 方言 |
|------|------|
| `EFLAGS` | `Ex_Flags` |
| `RFLAGS` | `Flags` |

### 2.6 段寄存器

| 原生   | 方言                  |
| ---- | ------------------- |
| `CS` | `Code_Segment`      |
| `DS` | `Data_Segment`      |
| `SS` | `Stack_Segment`     |
| `ES` | `Extra_Segment`     |
| `FS` | `F_Segment`         |
| `GS` | `G_Segment`         |

### 2.7 R8‑R15 系列（64 位默认不标位宽）
| 原生          | 方言         | 说明        |
| ----------- | ---------- | --------- |
| `R8`        | `r8`       | 64 位，无前缀  |
| `R8D`       | `r8_32bit` | 32 位必须加后缀 |
| `R8W`       | `r8_16bit` | 16 位      |
| `R8B`       | `r8_8bit`  | 8 位       |
| R9‑R15 同理类推 |            |           |

> **废弃说明**：`_reg` 后缀（如 `accumulator_reg`、`code_segment_reg`）为早期遗留写法，已废弃，不得再使用。规范拼写见上表（`Accumulator`、`Code_Segment` 等）。

### 2.8 8/16 位寄存器（位宽后缀，高字节用 `_high_`）

| 原生 | 方言 | 原生 | 方言 |
|------|------|------|------|
| `AL` | `Accumulator_8bit` | `AX` | `Accumulator_16bit` |
| `BL` | `Base_8bit` | `BX` | `Base_16bit` |
| `CL` | `Counter_8bit` | `CX` | `Counter_16bit` |
| `DL` | `Data_8bit` | `DX` | `Data_16bit` |
| `SIL` | `Source_Index_8bit` | `SI` | `Source_Index_16bit` |
| `DIL` | `Dest_Index_8bit` | `DI` | `Dest_Index_16bit` |
| `SPL` | `Stack_ptr_8bit` | `SP` | `Stack_ptr_16bit` |
| `BPL` | `Base_ptr_8bit` | `BP` | `Base_ptr_16bit` |
| `AH` | `Accumulator_high_8bit` | `IP` | `Instruction_ptr_16bit` |
| `BH` | `Base_high_8bit` | | |
| `CH` | `Counter_high_8bit` | | |
| `DH` | `Data_high_8bit` | | |


---

## 三、指令助记符命名表

### 3.1 数据传送
| 原生 | 方言 | 备注 |
|------|------|------|
| `mov` | `move` | |
| `movzx` | `move_with_0_extend` | 无位宽后缀时使用 |
| `movsx` | `move_with_sign_extend` | |
| `lea` | `load_effective_address` | |
| `push` | `push` | 保留 |
| `pop` | `pop` | |

### 3.2 带位宽的扩展传送（AT&T 展开式 → 方言）
| 原生 (AT&T) | 方言                                 | 说明          |
| --------- | ---------------------------------- | ----------- |
| `movzbl`  | `move_with_0_extend_8b_to_32b`     | byte → long |
| `movzbw`  | `move_with_0_extend_8b_to_16b`     | byte → word |
| `movzwl`  | `move_with_0_extend_16b_to_32b`    | word → long |
| `movzwq`  | `move_with_0_extend_16b_to_64b`    | word → quad |
| `movslq`  | `move_with_sign_extend_32b_to_64b` | long → quad |
| `movsbl`  | `move_with_sign_extend_8b_to_32b`  | byte → long |
| `movsbq`  | `move_with_sign_extend_8b_to_64b`  | byte → quad |
| `movsbw`  | `move_with_sign_extend_8b_to_16b`  | byte → word |

> 注：`b`=`8b`, `w`=`16b`, `l`=`32b`, `q`=`64b`；方言中位宽后缀一律使用 `_xb` 形式。

### 3.3 算术 / 逻辑（全拼化）
| 原生    | 方言             | 符号别名 |
| ----- | -------------- | ---- |
| `add` | `add`          |      |
| `sub` | `subtract`     |      |
| `mul` | `multiply`     |      |
| `div` | `divide`       |      |
| `adc` | `add_with_carry` |     |
| `sbb` | `subtract_with_borrow` |     |
| `imul` | `multiply_signed` |     |
| `idiv` | `divide_signed` |     |
| `inc` | `increment`    | `++` |
| `dec` | `decrement`    | `--` |
| `neg` | `negate`       |      |
| `and` | `and`          |      |
| `or`  | `or`           |      |
| `xor` | `xor`（首选）/ `exclusive_or`（可选拼写） |      |
| `not` | `not`          |      |
| `shl` | `shift_left`   |      |
| `shr` | `shift_right`  |      |
| `sar` | `shift_right_arithmetic` |      |
| `rol` | `rotate_left`  |      |
| `ror` | `rotate_right` |      |
| `rcl` | `rotate_left_with_carry` |      |
| `rcr` | `rotate_right_with_carry` |      |

> **说明**：`sal` 与 `shl` 同机器码，不单独设词，统一映射 `shift_left`。

> **符号限制**：`++` 和 `--` 是**唯一**允许的符号指令，其他算术/逻辑必须用全拼。

> **兼容别名（已废弃）**：旧版本的 `add_with` / `subtract_with` / `multiply_with` / `divide_with` / `and_with` / `or_with` / `xor_with` / `exclusive_or_with` 分别为 `add` / `subtract` / `multiply` / `divide` / `and` / `or` / `exclusive_or` 的等价拼写，仅保留供旧代码兼容，新代码一律使用规范拼写。

### 3.4 比较与测试
| 原生 | 方言 |
|------|------|
| `cmp` | `compare` |
| `test` | `test_bitwise_and` |

### 3.5 跳转
| 原生 | 方言 |
|------|------|
| `jmp` | `jump` |
| `je`  | `jump_if_equal` |
| `jne` | `jump_if_not_equal` |
| `jg`  | `jump_if_greater` |
| `jl`  | `jump_if_less` |
| `jge` | `jump_if_greater_or_equal` |
| `jle` | `jump_if_less_or_equal` |
| `ja`  | `jump_if_above` |
| `jb`  | `jump_if_below` |
| `jae` | `jump_if_above_or_equal` |
| `jbe` | `jump_if_below_or_equal` |
| `jo`  | `jump_if_overflow` |
| `jno` | `jump_if_not_overflow` |
| `js`  | `jump_if_sign` |
| `jns` | `jump_if_not_sign` |
| `jc`  | `jump_if_carry` |
| `jnc` | `jump_if_not_carry` |
| `jz`  | `jump_if_zero` |
| `jnz` | `jump_if_not_zero` |
| `jp`  | `jump_if_parity` |
| `jnp` | `jump_if_not_parity` |

### 3.6 调用 / 返回 / 其他
| 原生 | 方言 |
|------|------|
| `call` | `call` |
| `ret` | `return` |
| `nop` | `nop` |
| `int` | `interrupt` |
| `syscall` | `syscall` |
| `cpuid` | `cpu_id` |
| `leave` | `leave` |
| `enter` | `enter` |
| `loop` | `loop` |
| `loopne` | `loop_if_not_equal` |
| `loope` | `loop_if_equal` |
| `jrcxz` / `jecxz` / `jcxz` | `jump_if_counter_zero` |
| `xchg` | `exchange` |

### 3.7 符号扩展（就地，隐式操作 Accumulator / 被除数）
| 原生 | 方言 | 语义 |
|------|------|------|
| `cbw` | `sign_extend_8b_to_16b` | al → ax |
| `cwde` | `sign_extend_16b_to_32b` | ax → eax |
| `cdqe` | `sign_extend_32b_to_64b` | eax → rax |
| `cwd` | `sign_extend_dividend_16b_to_32b` | ax → dx:ax |
| `cdq` | `sign_extend_dividend_32b_to_64b` | eax → edx:eax |
| `cqo` | `sign_extend_dividend_64b_to_128b` | rax → rdx:rax |
| `movsxd` | `move_with_sign_extend_32b_to_64b` | 与 `movslq` 同义（见 3.1） |

---

## 四、操作数与语法

### 4.1 立即数
直接写数字，十六进制用 `0x` 前缀：
```
42
0x1A3F
```

### 4.2 内存寻址
统一使用 Intel 风格方括号，运算符用 `+`、`*`：
```
[Ex_Stack_ptr + 8]
[Ex_Base_ptr + Ex_Source_Index * 4]
[Accumulator]
```

### 4.3 标签
以 `.` 或字母开头，定义时后跟冒号：
```
.L1:
    jump .L1
```

### 4.4 操作数顺序
按指令类别采用两种顺序：

| 类别 | 顺序 | 适用指令 |
|------|------|----------|
| 算术 / 逻辑 / 比较类 | **目标在左**（`dest, src`，与 Intel 一致） | `add` `subtract` `multiply` `divide` `add_with_carry` `subtract_with_borrow` `multiply_signed` `divide_signed` `increment` `decrement` `negate` `not` `and` `or` `xor` `compare` `test_bitwise_and` `shift_left` `shift_right` `shift_right_arithmetic` `rotate_left` `rotate_right` `rotate_left_with_carry` `rotate_right_with_carry` |
| 传送族 | **源在前**（`src, dest`，直觉 "move A to B"，与 Intel 相反） | `move` `move_with_0_extend` `move_with_sign_extend` `move_with_sign_extend_32b_to_64b`（及 3.2 位宽变体）`load_effective_address` |
| 顺序无关 | 操作数对称 | `exchange` |

要点：

- `load_effective_address` 的对象是**地址表达式**，故地址在前。
- 单操作数指令不受影响。

### 4.5 objdump 符号（Unix ELF 与 Windows PE 通用）
反汇编产物中的 `<...>` 符号（标签定义与引用）**原样保留**，不参与语义化：

- 标签定义：`<main>:`、`<.plt>:`、`<__libc_start_main@plt>:`
- 引用 / 偏移：`<main+0x3f>`、`<_start+0xe>`、`call <add>`

转换器对 `<...>` 区间做占位符保护，避免助记符/寄存器替换误伤符号名（如 `<ret>` 不被替换为 `<return>`）。语法高亮：定义归 `exasmLabel`，引用归 `exasmObjdumpRef`（链接 `Label`）。objdump 的 `...` 省略标记行原样透传。
- 详细规则与转换器实现见 `guide.md`。

---

## 五、Vim 语法高亮（exasm.vim）组定义

| 语法组 | 包含内容 | 建议链接 |
|--------|----------|----------|
| `exasmComment` | `;` 注释 | `Comment` |
| `exasmTodo` | `TODO` / `FIXME` / `XXX` | `Todo` |
| `exasmInstruction` | 普通指令全拼 | `Statement` |
| `exasmInstructionComplex` | 带位宽扩展传送 | `Statement` |
| `exasmSymbolicInst` | `++` `--` 符号指令 | `Statement` |
| `exasmReg32` | `Ex_...` 寄存器 | `Type` |
| `exasmReg64` | 64 位通用寄存器（如 `Accumulator`） | `Type` |
| `exasmSegReg32` | 段寄存器（如 `Code_Segment`） | `Type` |
| `exasmSegReg64` | 段寄存器（如 `F_Segment`） | `Type` |
| `exasmRegRxBitSuffix` | `rN_(8/16/32)bit`（`r8_8bit` 等） | `Type` |
| `exasmReg8` | 8 位寄存器（如 `Accumulator_8bit`） | `Type` |
| `exasmReg16` | 16 位寄存器（如 `Counter_16bit`） | `Type` |
| `exasmBitQualifier` | 位宽限定符后缀 `_(8|16|32)bit` 及 `_high_Nbit` | `Identifier` |
| `exasmRegRxDefault` | `r8` ~ `r15` | `Type` |
| `exasmMemory` | `[...]` 区域 | `String` |
| `exasmAddrOp` | 内存引用中的 `+` `*` | `Operator` |
| `exasmNumber` | 立即数 | `Number` |
| `exasmLabel` / `exasmLabelRef` | 标签定义/引用 | `Label` |
| `exasmObjdumpRef` | objdump `<...>` 符号引用 | `Label` |

---

## 六、方言 ↔ 原生双向映射规则

1. **寄存器**：直接查表替换（本规范第二、三节）。
2. **指令助记符**：
   - 方言 → 原生：查表，展开符号指令（`++` → `inc`，`--` → `dec`）。
   - 原生 → 方言：查表，根据上下文决定是否输出符号形式（可配置）。
3. **内存引用**：方言方括号 → Intel 直接保留；方言 → AT&T 时转换为 `disp(base, index, scale)` 形式。
4. **立即数**：保持不变。
5. **位宽后缀**：方言中显式标注 `_8b` 等，转换为 Intel 时生成 `byte ptr` 等限定符；转换为 AT&T 时作为指令后缀。

---

## 七、后续扩展规划

- **Thumb / ARM 支持**：沿用相同命名原则（全拼、无 `_reg` 后缀），架构名作为文件类型或选项。
- **SIMD / FPU 指令**：按需扩展，遵循相同全拼规则。
- **更多伪指令**：如 `++` / `--` 模式，可谨慎添加，但必须保证双向映射无歧义。

---

## 修订记录

| 版本 | 日期 | 变更 |
|------|------|------|
| v1.8 | 2026-08-15 | 位宽限定符高亮：8/16 位命名寄存器（`Accumulator_8bit` 等）的 `_(8|16|32)bit` 及 `_high_Nbit` 后缀抽为 `exasmBitQualifier`（gruvbox 下青色 aqua `#8ec07c`，默认链接 `Identifier`），基名保持 `Type`；**r8-r15（`r8_32bit` 等）整体 `Type`，不拆后缀**；8/16 位寄存器由 `syntax keyword` 改为 `syntax match`（`contains=` 子高亮，`syntax keyword` 不支持 `contains`） |
| v1.7 | 2026-08-15 | 新增 objdump `<...>` 符号支持（§4.5，Unix ELF 与 Windows PE 通用）：转换器占位符保护防误伤，`...` 省略标记透传；§5 新增 `exasmObjdumpRef` 组 |
| v1.6 | 2026-08-15 | 新增操作数顺序约定（§4.4）：算术/逻辑/比较类目标在左，传送族源在前（`move A to B`，lea 的对象为地址）；P1 扩展 21 词：移位/旋转（`shift_left` 等，`sal` 省略）、符号扩展（`sign_extend_*_b_to_*_b` 位宽式，§3.7）、栈控制（`loop_if_*`、`jump_if_counter_zero`）、`exchange`；`jump_if_no_overflow` 统一为 `jump_if_not_overflow`；§5 语法组名对齐实现（`exasmReg32`、`exasmSegReg32/64`、`exasmRegRxBitSuffix`、`exasmRegRxDefault`，补 `exasmTodo`） |
| v1.5 | 2026-08-15 | 新增 2.8 8/16 位寄存器表（21 条）：位宽后缀 `_8bit`/`_16bit`，高字节 `_high_` 命名；§5 新增 `exasmReg8`/`exasmReg16` 组 |
| v1.4 | 2026-08-15 | §5 `exasmRegBitSuffix` 建议链接 `Special` → `Type`；r8 位宽匹配使用 `\v` 模式的裸 `>` 词尾边界（`\>` 在 very magic 下为字面字符） |
| v1.3 | 2026-08-15 | `exclusive_or` 定位为可选拼写（非首选），`xor` 保持首选；补全 3.5 跳转表缺失的 6 条（`jc`/`jnc`/`jz`/`jnz`/`jp`/`jnp`）；条件跳转拼写以 `_or_equal` 为准（`jump_if_greater_or_equal` 等） |
| v1.2 | 2026-08-15 | 废弃 `_reg` 后缀（早期遗留写法）：2.3–2.6 寄存器与段寄存器改为无后缀形式（`Accumulator`、`Code_Segment` 等），同步原则示例、§4 示例、§5 内容与 §7 扩展规划；指针寄存器拼写定为 `Ex_Inst_ptr` / `Instruction_ptr` |
| v1.1 | 2026-08-15 | 位宽限定符定为后缀式（`r8_32bit`，原示例 `32bit_r8` 作废）；扩展传送统一为 `_with_` 拼写（`move_with_0_extend` / `move_with_sign_extend`）；新增 `add_with_carry` / `subtract_with_borrow` / `multiply_signed` / `divide_signed`；旧 `_with` 族标记为废弃兼容别名；§5 组名 `exasmRegBitPrefix` 改为后缀式 `exasmRegBitSuffix` |
| v1.0 | - | 初稿 |

**v1.8 终稿确认。**  
所有规则已在对话中逐条达成一致，可以作为开发文档使用。