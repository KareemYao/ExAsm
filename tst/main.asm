
main:     file format elf32-i386


Disassembly of section .init:

<_init>:
	sub    esp,0xc
	call   <frame_dummy>
	call   <__do_global_ctors_aux>
	add    esp,0xc
	ret    

Disassembly of section .plt:

<.plt>:
	push   DWORD PTR [ebx+0x4]
	jmp    DWORD PTR [ebx+0x8]
	add    BYTE PTR [eax],al
	...

<__libc_start_main@plt>:
	jmp    DWORD PTR [ebx+0xc]
	push   0x0
	jmp    <.plt>

Disassembly of section .plt.got:

<__cxa_finalize@plt>:
	jmp    DWORD PTR [ebx+0x10]
	xchg   ax,ax

<__register_frame_info_bases@plt>:
	jmp    DWORD PTR [ebx+0x18]
	xchg   ax,ax

<__deregister_frame_info_bases@plt>:
	jmp    DWORD PTR [ebx+0x20]
	xchg   ax,ax

Disassembly of section .text:

<_start>:
	xor    ebp,ebp
	mov    eax,esp
	and    esp,0xfffffff0
	push   eax
	push   eax
	call   <_start+0xe>
	add    DWORD PTR [esp],0x2ea2
	push   eax
	call   <_start_c>

<_start_c>:
	push   ebx
	call   <__x86.get_pc_thunk.bx>
	add    ebx,0x2f4f
	sub    esp,0x10
	mov    eax,DWORD PTR [esp+0x18]
	push   0x0
	lea    edx,[eax+0x4]
	push   DWORD PTR [ebx+0x2c]
	push   DWORD PTR [ebx+0x14]
	push   edx
	push   DWORD PTR [eax]
	push   DWORD PTR [ebx+0x28]
	call   <__libc_start_main@plt>
	add    esp,0x28
	pop    ebx
	ret    

<__x86.get_pc_thunk.bx>:
	mov    ebx,DWORD PTR [esp]
	ret    
	xchg   ax,ax
	xchg   ax,ax
	xchg   ax,ax
	xchg   ax,ax
	xchg   ax,ax

<deregister_tm_clones>:
	call   <__x86.get_pc_thunk.dx>
	add    edx,0x2f0b
	lea    ecx,[edx+0x34]
	lea    eax,[edx+0x34]
	cmp    eax,ecx
	je     <deregister_tm_clones+0x38>
	mov    eax,DWORD PTR [edx+0x24]
	test   eax,eax
	je     <deregister_tm_clones+0x38>
	push   ebp
	mov    ebp,esp
	sub    esp,0x14
	push   ecx
	call   eax
	add    esp,0x10
	leave  
	ret    
	lea    esi,[esi+eiz*1+0x0]
	nop
	ret    
	lea    esi,[esi+eiz*1+0x0]

<register_tm_clones>:
	call   <__x86.get_pc_thunk.dx>
	add    edx,0x2ecb
	push   ebp
	mov    ebp,esp
	push   ebx
	lea    ecx,[edx+0x34]
	lea    eax,[edx+0x34]
	sub    esp,0x4
	sub    eax,ecx
	mov    ebx,eax
	shr    eax,0x1f
	sar    ebx,0x2
	add    eax,ebx
	sar    eax,1
	je     <register_tm_clones+0x42>
	mov    edx,DWORD PTR [edx+0x1c]
	test   edx,edx
	je     <register_tm_clones+0x42>
	sub    esp,0x8
	push   eax
	push   ecx
	call   edx
	add    esp,0x10
	mov    ebx,DWORD PTR [ebp-0x4]
	leave  
	ret    
	lea    esi,[esi+eiz*1+0x0]
	xchg   ax,ax

<__do_global_dtors_aux>:
	push   ebp
	mov    ebp,esp
	push   edi
	call   <__x86.get_pc_thunk.di>
	add    edi,0x2e77
	push   esi
	push   ebx
	sub    esp,0xc
	cmp    BYTE PTR [edi+0x34],0x0
	jne    <__do_global_dtors_aux+0xa0>
	mov    edx,DWORD PTR [edi+0x10]
	test   edx,edx
	je     <__do_global_dtors_aux+0x3e>
	sub    esp,0xc
	push   DWORD PTR [edi+0x30]
	mov    ebx,edi
	call   <__cxa_finalize@plt>
	add    esp,0x10
	lea    esi,[edi-0xc8]
	lea    ebx,[edi-0xc4]
	mov    eax,DWORD PTR [edi+0x38]
	sub    ebx,esi
	sar    ebx,0x2
	sub    ebx,0x1
	cmp    eax,ebx
	jae    <__do_global_dtors_aux+0x76>
	lea    esi,[esi+eiz*1+0x0]
	add    eax,0x1
	mov    DWORD PTR [edi+0x38],eax
	call   DWORD PTR [esi+eax*4]
	mov    eax,DWORD PTR [edi+0x38]
	cmp    eax,ebx
	jb     <__do_global_dtors_aux+0x60>
	call   <deregister_tm_clones>
	mov    eax,DWORD PTR [edi+0x20]
	test   eax,eax
	je     <__do_global_dtors_aux+0x99>
	sub    esp,0xc
	lea    eax,[edi-0x1f54]
	mov    ebx,edi
	push   eax
	call   <__deregister_frame_info_bases@plt>
	add    esp,0x10
	mov    BYTE PTR [edi+0x34],0x1
	lea    esp,[ebp-0xc]
	pop    ebx
	pop    esi
	pop    edi
	pop    ebp
	ret    
	lea    esi,[esi+eiz*1+0x0]
	nop

<frame_dummy>:
	push   ebp
	call   <frame_dummy+0x6>
	pop    edx
	add    edx,0x2dca
	mov    ebp,esp
	push   ebx
	call   <__x86.get_pc_thunk.bx>
	add    ebx,0x2dbb
	sub    esp,0x4
	mov    eax,DWORD PTR [ebx+0x18]
	test   eax,eax
	je     <frame_dummy+0x41>
	lea    eax,[ebx+0x3c]
	push   edx
	push   0x0
	push   eax
	lea    eax,[ebx-0x1f54]
	push   eax
	call   <__register_frame_info_bases@plt>
	add    esp,0x10
	mov    ebx,DWORD PTR [ebp-0x4]
	leave  
	jmp    <register_tm_clones>

<__x86.get_pc_thunk.dx>:
	mov    edx,DWORD PTR [esp]
	ret    

<__x86.get_pc_thunk.di>:
	mov    edi,DWORD PTR [esp]
	ret    

<main>:
	push   ebp
	mov    ebp,esp
	call   <__x86.get_pc_thunk.ax>
	add    eax,0x2d76
	mov    eax,0x0
	pop    ebp
	ret    

<__x86.get_pc_thunk.ax>:
	mov    eax,DWORD PTR [esp]
	ret    
	xchg   ax,ax
	xchg   ax,ax
	xchg   ax,ax

<__do_global_ctors_aux>:
	call   <__x86.get_pc_thunk.dx>
	add    edx,0x2d5b
	mov    eax,DWORD PTR [edx-0xd0]
	cmp    eax,0xffffffff
	je     <__do_global_ctors_aux+0x40>
	push   ebp
	mov    ebp,esp
	push   ebx
	lea    ebx,[edx-0xd0]
	sub    esp,0x4
	lea    esi,[esi+eiz*1+0x0]
	nop
	call   eax
	mov    eax,DWORD PTR [ebx-0x4]
	sub    ebx,0x4
	cmp    eax,0xffffffff
	jne    <__do_global_ctors_aux+0x28>
	mov    ebx,DWORD PTR [ebp-0x4]
	leave  
	ret    
	lea    esi,[esi+0x0]
	ret    

Disassembly of section .fini:

<_fini>:
	sub    esp,0xc
	call   <__do_global_dtors_aux>
	add    esp,0xc
	ret    
