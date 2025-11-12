function! RefineSelectedText()
  let l:lines = getline("'<", "'>")
  let l:text = join(l:lines, "\n")
  let l:pycmd = 'import sys, base64; print(base64.b64encode(sys.stdin.buffer.read()).decode())'
  let l:encoded = system('python3 -c "' . l:pycmd . '"', l:text)
  let l:encoded = substitute(l:encoded, '\n', '', 'g')
  let l:encoded = substitute(l:encoded, '\r', '', 'g')
  let l:json_body = '{"text_b64":"' . l:encoded . '"}'
  let l:cmd = 'curl -s -X POST http://127.0.0.1:8000/refine -H "Content-Type: application/json" -d ' . shellescape(l:json_body)
  let l:response = system(l:cmd)
  let l:py_parse = "import sys, json; print(json.load(sys.stdin)['result'])"
  let l:refined = system('python3 -c ' . shellescape(l:py_parse), l:response)
  call append(line("'>"), "")
  call append(line("'>") + 1, "Refined text:")
  call append(line("'>") + 2, split(l:refined, "\n"))
  echo "Refined message inserted."
endfunction

vnoremap <silent> <Space>u :<C-u>call RefineSelectedText()<CR>
