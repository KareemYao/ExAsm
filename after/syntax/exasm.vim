" after/syntax/exasm.vim - 动态标签引用高亮
if exists("b:did_updateLabels")
    finish
endif
let b:did_updateLabels = 1

setlocal iskeyword+=.

function! UpdateExasmLabels()
    silent! syntax clear exasmLabelRef
    let labels = []
    for lnum in range(1, line('$'))
        let line = getline(lnum)
        let label_match = matchstr(line, '^\s*\zs\.\=[a-zA-Z_][a-zA-Z0-9_.]*:\ze')
        if !empty(label_match)
            call add(labels, label_match[:-2])
        endif
    endfor
    if empty(labels)
        return
    endif
    execute 'syntax keyword exasmLabelRef ' . join(labels, ' ')
    highlight default link exasmLabelRef Label
endfunction

augroup exasm_dynamic_labels
    autocmd!
    autocmd BufEnter,TextChanged,TextChangedI <buffer> call UpdateExasmLabels()
augroup END

call UpdateExasmLabels()
