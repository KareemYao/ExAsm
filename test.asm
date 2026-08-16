; Intel style
start:
    mov rax, [rsp]
    add rax, 8
    sub rax, 4
    mul rax
    cmp rax, 0
    movsx rax, esp
    je  done
    call print
done:
    ret
