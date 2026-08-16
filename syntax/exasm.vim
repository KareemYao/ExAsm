" Vim syntax file for .exasm
" Semanticized x86 Assembly Dialect
" Maintainer: Karl Yao
" Latest Revision: 2026-08-15

if exists ("b:current_syntax")
    finish
endif

" ---- 1. Comment ----
syntax match exasmComment ";.*$" contains=exasmTodo
syntax keyword exasmTodo TODO FIXME XXX 

" ---- 2. Label   ----
syntax match exasmLabel "\v\.?[a-zA-Z_][a-zA-Z0-9_.]*:"he=e-1
" objdump 风格符号（Unix ELF 与 Windows PE 通用）
syntax match exasmObjdumpRef "<[^>]\+>"
syntax match exasmLabel "<[^>]\+>:"he=e-1

" ---- 3. Mnemonic Instruction ----

" Basic Instruction
syntax keyword exasmInstruction move push pop
syntax keyword exasmInstruction compare call return nop
syntax keyword exasmInstruction load_effective_address
syntax keyword exasmInstruction test_bitwise_and
syntax keyword exasmInstruction interrupt syscall cpu_id

syntax keyword exasmInstruction jump
syntax keyword exasmInstruction jump_if_equal jump_if_not_equal
syntax keyword exasmInstruction jump_if_greater jump_if_less
syntax keyword exasmInstruction jump_if_greater_or_equal jump_if_less_or_equal
syntax keyword exasmInstruction jump_if_above jump_if_above_or_equal
syntax keyword exasmInstruction jump_if_below jump_if_below_or_equal
syntax keyword exasmInstruction jump_if_carry jump_if_not_carry
syntax keyword exasmInstruction jump_if_zero jump_if_not_zero
syntax keyword exasmInstruction jump_if_overflow jump_if_not_overflow
syntax keyword exasmInstruction jump_if_sign jump_if_not_sign
syntax keyword exasmInstruction jump_if_parity jump_if_not_parity

" Arithmetic / Logic Instruction
syntax keyword exasmInstruction add subtract multiply divide
syntax keyword exasmInstruction add_with subtract_with multiply_with divide_with
syntax keyword exasmInstruction add_with_carry subtract_with_borrow multiply_signed divide_signed
syntax keyword exasmInstruction and or xor not negate exclusive_or
syntax keyword exasmInstruction and_with or_with xor_with exclusive_or_with
syntax keyword exasmInstruction increment decrement
syntax keyword exasmInstruction shift_left shift_right shift_right_arithmetic
syntax keyword exasmInstruction rotate_left rotate_right rotate_left_with_carry rotate_right_with_carry
syntax keyword exasmInstruction sign_extend_8b_to_16b sign_extend_16b_to_32b sign_extend_32b_to_64b
syntax keyword exasmInstruction sign_extend_dividend_16b_to_32b sign_extend_dividend_32b_to_64b sign_extend_dividend_64b_to_128b
syntax keyword exasmInstruction leave enter loop loop_if_not_equal loop_if_equal jump_if_counter_zero exchange

" Extanded Move Instruction with bit width suffix
syntax match exasmInstructionComplex "\vmove(_\d+b_to_\d+b)?_?(_with_)?(0|sign)_ext(end)?(_\d+b_to_\d+b)?"

" Sign Instructions
syntax match exasmSymbolicInst "\v^\s*(\+\+|--)"

" ---- 4. Register ----
" 32bit Register
syntax keyword exasmReg32 Ex_Accumulator  Ex_Base     Ex_Counter   Ex_Data
syntax keyword exasmReg32 Ex_Source_Index Ex_Dest_Index
syntax keyword exasmReg32 Ex_Stack_ptr    Ex_Base_ptr Ex_Inst_ptr
syntax keyword exasmReg32 Ex_Flags

" 64bit Register
syntax keyword exasmReg64 Accumulator   Base    Counter  Data
syntax keyword exasmReg64 Source_Index  Dest_Index 
syntax keyword exasmReg64 Stack_ptr Base_ptr Instruction_ptr 
syntax keyword exasmReg64 Flags

" Segment Register
syntax keyword exasmSegReg32 Code_Segment  Data_Segment  Stack_Segment
syntax keyword exasmSegReg32 Extra_Segment 
syntax keyword exasmSegReg64 F_Segment     G_Segment

" 位宽限定符后缀（黄色，仅用于 8/16 位命名寄存器，含 _high_）
syntax match exasmBitQualifier "\v_high_(8|16|32)bit|_(8|16|32)bit" contained

" R8-R15 with bit width suffix（整体 Type，不拆位宽后缀）
syntax match exasmRegRxBitSuffix "\v<r(1[0-5]|[8-9])_(8|16|32)bit>"
" R8-R15 in Default
syntax match exasmRegRxDefault   "\v<r(1[0-5]|[8-9])>" 

" 8bit Register (low/high byte)
syntax match exasmReg8 "\v<(Accumulator_high|Base_high|Counter_high|Data_high|Accumulator|Base|Counter|Data|Source_Index|Dest_Index|Stack_ptr|Base_ptr)_8bit>" contains=exasmBitQualifier
" 16bit Register
syntax match exasmReg16 "\v<(Accumulator|Base|Counter|Data|Source_Index|Dest_Index|Stack_ptr|Base_ptr|Instruction_ptr)_16bit>" contains=exasmBitQualifier

" ---- 5. Memory Access ----
syntax region exasmMemory start="\[" end="\]"
    \ contains=
    \   exasmRegRxBitSuffix,exasmRegRxDefault,
    \   exasmReg8,exasmReg16,
    \   exasmSegReg32,exasmSegReg64,
    \   exasmReg32,exasmReg64,
    \   exasmNumber,exasmLabelRef,
    \   exasmAddrOp

" Operator in memory address (e.g + and *)
syntax match exasmAddrOp "[+\*]" contained

" ---- 6. Number ----
syntax match exasmNumber "\<0x[0-9a-fA-F]\+\>"
syntax match exasmNumber "\<\d\+\>"

" ---- 7. Hightlight Group ----
highlight default link exasmComment         Comment
highlight default link exasmTodo            Todo
highlight default link exasmLabel           Label
highlight default link exasmLabelRef        Label
highlight default link exasmObjdumpRef      Label
highlight default link exasmInstruction     Statement
highlight default link exasmInstructionComplex Statement
highlight default link exasmSymbolicInst    Statement
highlight default link exasmReg32           Type
highlight default link exasmReg64           Type
highlight default link exasmSegReg32        Type
highlight default link exasmSegReg64        Type
highlight default link exasmRegRxBitSuffix Type
highlight default link exasmRegRxDefault    Type
highlight default link exasmReg8            Type
highlight default link exasmReg16           Type
highlight default link exasmBitQualifier    Identifier
highlight default link exasmMemory          String
highlight default link exasmNumber          Number
highlight default link exasmAddrOp          Operator

if exists('g:colors_name')
    if g:colors_name ==# 'gruvbox'
        " Mnemonic Instruction --> Gruvbox LightBlue
        highlight exasmInstruction          ctermfg=109, guifg=#83a598 
        highlight exasmInstructionComplex   ctermfg=109, guifg=#83a598 
        highlight exasmSymbolicInst         ctermfg=109, guifg=#83a598 
        " Register             --> Gruvbox LightBlue
        highlight exasmReg32                ctermfg=109, guifg=#83a598 
        highlight exasmReg64                ctermfg=109, guifg=#83a598 
        highlight exasmSegReg32             ctermfg=109, guifg=#83a598 
        highlight exasmSegReg64             ctermfg=109, guifg=#83a598 
        highlight exasmRegRxBitSuffix        ctermfg=109, guifg=#83a598 
        highlight exasmBitQualifier          ctermfg=108, guifg=#8ec07c 
        highlight exasmRegRxDefault          ctermfg=109, guifg=#83a598 
        highlight exasmReg8                  ctermfg=109, guifg=#83a598 
        highlight exasmReg16                 ctermfg=109, guifg=#83a598 
        " Memory Reference     --> Grubbox LightWhite
        highlight exasmMemory               ctermfg=223, guifg=#ebdbb2 
    endif
endif


let b:current_syntax = "exasm"
