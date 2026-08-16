
tst    /demo.o:     file format pe-x86-64


Disassembly of section .text:

<add>:
push   rbp
mov    rbp, rsp
mov    DWORD PTR [rbp+0x10], ecx
mov    DWORD PTR [rbp+0x18], edx
mov    edx, DWORD PTR [rbp+0x10]
mov    eax, DWORD PTR [rbp+0x18]
add    eax,edx
pop    rbp
    ret

<main>:
push   rbp
mov    rbp, rsp
sub    rsp,0x30
call   <main+0xd>
mov    DWORD PTR [rbp-0xc], 0x5
mov    DWORD PTR [rbp-0x10], 0x7
mov    DWORD PTR [rbp-0x4], 0x0
mov    DWORD PTR [rbp-0x8], 0x0
jmp    <main+0x3f>
mov    edx, DWORD PTR [rbp-0x8]
mov    eax, DWORD PTR [rbp-0xc]
mov    ecx, eax
call   <add>
add    DWORD PTR [rbp-0x4],eax
add    DWORD PTR [rbp-0x8],0x1
cmp    DWORD PTR [rbp-0x8],0x9
jle    <main+0x2b>
mov    eax, DWORD PTR [rbp-0x4]
add    rsp,0x30
pop    rbp
    ret
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
    nop
