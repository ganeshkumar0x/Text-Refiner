<h1 align="center">Text Refiner</h1>

<p align="center">A FastAPI service that refines text using Google's Gemini AI with seamless Vim integration.</p>

## Installation

### 1. Download the executable
```sh
sudo curl -sL "https://raw.githubusercontent.com/ganeshkumar0x/Text-Refiner/refs/heads/main/text_refiner" -o /usr/local/bin/text_refiner
sudo chmod +x /usr/local/bin/text_refiner
```

### 2. Set up API key
Add your Gemini API key to `~/.bashrc`:
```sh
echo 'export GEMINI_API_KEY="your_gemini_api_key_here"' >> ~/.bashrc
source ~/.bashrc
```

### 3. Add to startup
Add to your `~/.xinitrc` before the window manager:
```sh
text_refiner &
```

### 4. Vim integration
Add to your `~/.vimrc`:
```vim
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
```

## Usage
1. Start the service (automatically via `.xinitrc`)
2. In Vim, select text and press `Space + u`
3. Refined text will be inserted below your selection

## Building from Source
If you need to modify the code:

```sh
pip install -r requirements.txt
pyinstaller --onefile --hidden-import=langchain_core._api.deprecation text_refiner.py
```

## Uninstallation
```sh
sudo rm /usr/local/bin/text_refiner
```
