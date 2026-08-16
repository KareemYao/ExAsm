; ExAsm 语法展示 —— Intel 源文件
; 用 intel2exasm.py 可转换为 test.exasm（语义化方言）
; 覆盖：全部指令助记符、寄存器全位宽、内存寻址、标签、注释

start:

; ---- 数据传送（方言为 move 族，源在前） ----
    mov     rax, rbx                ; 寄存器 → 寄存器
    mov     rax, [rsp]              ; 内存 → 寄存器
    mov     [rbp-8], rax            ; 寄存器 → 内存
    mov     [rbx], 42               ; 立即数 → 内存
    mov     rax, 0x1A3F             ; 立即数（十六进制）→ 寄存器
    movzx   eax, bl                 ; 零扩展（源在前）
    movsx   rax, cx                 ; 符号扩展（源在前）
    movsxd  rax, eax                ; 32→64 位符号扩展
    lea     rax, [rbp+8]            ; 取有效地址（对象是地址，地址在前）
    lea     rcx, [rax+rcx*4+16]     ; 基址 + 索引*比例 + 位移
    push    rbp
    pop     rbp
    nop

; ---- 算术（方言 dest 在左） ----
    add     rax, 8
    sub     rbx, rcx
    mul     rdx
    div     rsi
    adc     rax, 1
    sbb     rax, 2
    imul    rax, rbx
    idiv    rcx
    inc     rax
    dec     rax
    neg     rax

; ---- 逻辑 ----
    and     rax, 0xFF
    or      rax, rbx
    xor     rax, rax
    not     rax

; ---- 移位 / 旋转 ----
    shl     eax, 1
    shr     rax, 2
    sar     ebx, 3
    rol     ax, 4
    ror     cx, 5
    rcl     dl, 1
    rcr     bh, 1

; ---- 符号扩展（就地，无操作数） ----
    cbw
    cwde
    cdqe
    cwd
    cdq
    cqo

; ---- 比较 / 测试 ----
    cmp     rax, 0
    test    eax, eax

; ---- 跳转（方言 jump_if_* 全拼） ----
    jmp     done
    je      done
    jne     done
    jg      done
    jl      done
    jge     done
    jle     done
    ja      done
    jae     done
    jb      done
    jbe     done
    jc      done
    jnc     done
    jz      done
    jnz     done
    jo      done
    jno     done
    js      done
    jns     done
    jp      done
    jnp     done

; ---- 栈 / 控制 ----
    call    print
    ret
    leave
    enter   0
    loop    done
    loopne  done
    loope   done
    jrcxz   done

; ---- 交换 / 系统 ----
    xchg    rax, rbx
    int     0x80
    syscall
    cpuid

; ---- 寄存器全位宽 ----
    mov     r8b, r9w                ; r8 位宽后缀
    mov     r10d, r11
    mov     r12, r13
    mov     r15d, 0x0F
    mov     al, bl                  ; 8 位低位
    mov     ah, bh                  ; 8 位高位
    mov     cl, dl
    mov     ch, dh
    mov     sil, dil
    mov     spl, bpl
    mov     ax, bx                  ; 16 位
    mov     cx, dx
    mov     si, bp
    mov     sp, ax
    mov     ip, bx                  ; 16 位指令指针（仅作词汇展示）
    mov     ax, cs                  ; 段寄存器
    mov     bx, ds
    mov     cx, ss
    mov     dx, es
    mov     si, fs
    mov     di, gs

; ---- 内存寻址 ----
    mov     rax, [rsp]
    mov     rax, [rbp+8]
    mov     rax, [rax+rcx*4]
    mov     eax, [esi+edi*2+16]
    mov     rax, [rip+0x20]

; ---- 标签（含 . 前缀本地标签） ----
.L1:
    jmp     .L1

done:
