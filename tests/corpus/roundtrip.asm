; basic moves and arithmetic
mov    rax, [rsp]
add    rax, 8
sub    rax, 4
mul    rax
div    rbx
adc    rax, 8
sbb    rax, 4
imul   rbx
idiv   rcx
inc    rax
dec    rax
neg    rax
and    rax, 0x1A3F
or     rax, 42
xor    eax, ebx
not    rax
lea    rax, [rbp+8]
cmp    rax, 0
test   eax, eax
movzx  eax, bl
movsx  rax, cx
push   rbp
pop    rbp
nop
ret
syscall
cpuid
int    0x80
call   print
; jumps
jmp    done
je     done
jne    done
jg     done
jl     done
jge    done
jle    done
ja     done
jae    done
jb     done
jbe    done
jc     done
jnc    done
jz     done
jnz    done
jo     done
jno    done
js     done
jns    done
jp     done
jnp    done
; registers and memory
mov    rax, [rax+rcx*4]
mov    ebx, [ebx+0x4]
mov    r8b, r9w
mov    r10d, r11
mov    r15d, 0x0F
mov    ax, cs
mov    eax, [esi+edi*2]
mov    rax, -8
cmp    [rbp-8], 0
mov    [rbx], 42
; 8/16 bit registers
mov    bl, al
mov    cl, dl
mov    ah, bh
mov    sil, dil
mov    spl, bpl
mov    ax, bx
mov    cx, dx
mov    si, bp
mov    sp, ax
mov    bp, di
mov    ip, bx
; shift / rotate
shl    eax, 1
shr    rax, 2
sar    ebx, 3
rol    ax, 4
ror    cx, 5
rcl    dl, 1
rcr    bh, 1
; sign extend
cbw
cwde
cdqe
cwd
cdq
cqo
movsxd rax, eax
; stack / control
leave
enter  0
loop   done
loopne done
loope  done
jrcxz  done
; exchange
xchg   rax, rbx

done: ; end
; objdump symbols (Unix ELF + Windows PE)
<add>:
call   <add>
jmp    <main+0x3f>
call   <ret>
call   <__libc_start_main@plt>
jmp    <_start+0xe>
<.plt>:
