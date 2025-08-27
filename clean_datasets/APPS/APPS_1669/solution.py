import sys, os, math
from io import StringIO

def solve(stdin_input: str) -> str:
    _old_stdin = sys.stdin
    _old_stdout = sys.stdout
    _buf = stdin_input if isinstance(stdin_input, str) else str(stdin_input)
    if not _buf.endswith('\n'): _buf = _buf + '\n'
    sys.stdin = StringIO(_buf)
    sys.stdout = StringIO()
    try:
        _SRC = "def main():\n\tt = int(input())\n\treserved = set(input().split())\n\n\tlines = int(input())\n\tcode = ''\n\tfor i in range(lines):\n\t\tcode += input() + '\\n'\n\n\tdef is_word(suspect):\n\t\tif suspect[0].isdigit(): return False\n\t\tfor x in suspect:\n\t\t\tif (not x.isalpha()) and (not x in {'_', '$'}) and (not x.isdigit()):\n\t\t\t\treturn False\n\t\treturn True\n\n\tdef is_token(suspect):\n\t\tif suspect in reserved: return True\n\t\tif is_word(suspect): return True\n\t\tif suspect.isdigit(): return True\n\t\treturn False\n\n\tdef remove_comments(code):\n\t\trez = ''\n\t\tstate = None\n\t\tfor i in range(len(code)):\n\t\t\tif code[i] == '#':\n\t\t\t\tstate = 'comment'\n\t\t\telif code[i] == '\\n':\n\t\t\t\trez += code[i]\n\t\t\t\tstate = None\n\t\t\telse:\n\t\t\t\tif state != 'comment':\n\t\t\t\t\trez += code[i]\n\t\treturn rez\n\n\tcode = remove_comments(code)\n\tcode = code.replace('\\n', ' ')\n\n\tdef split(code):\n\t\ttokens = []\n\t\ti = 0\n\t\twhile i < len(code):\n\t\t\tif code[i] == ' ':\n\t\t\t\ti += 1\n\t\t\t\tcontinue\n\t\t\tfor l in range(min(len(code), 90), 0, -1):\n\t\t\t\tif is_token(code[i:i + l]):\n\t\t\t\t\ttokens.append(code[i:i + l])\n\t\t\t\t\ti += l\n\t\t\t\t\tbreak\n\t\t\telse:\n\t\t\t\treturn []\n\t\treturn tokens\n\n\tdef minmize(tokens):\n\t\tall = []\n\t\tpref = [chr(i + ord('a')) for i in range(26)]\n\t\tall.extend(pref)\n\t\tfor ext in range(3):\n\t\t\tcur = []\n\t\t\tfor i in range(26):\n\t\t\t\tfor p in pref:\n\t\t\t\t\tcur.append(p + chr(i + ord('a')))\n\t\t\tcur.sort()\n\t\t\tall.extend(cur)\n\t\t\tpref = cur[::]\n\n\t\tall.reverse()\n\t\tzip = dict()\n\t\tfor i in range(len(tokens)):\n\t\t\tif not tokens[i] in reserved and not tokens[i][0].isdigit():\n\t\t\t\tif not zip.get(tokens[i], None):\n\t\t\t\t\twhile all[-1] in reserved:\n\t\t\t\t\t\tall.pop()\n\t\t\t\t\tzip[tokens[i]] = all[-1]\n\t\t\t\t\tall.pop()\n\t\t\t\ttokens[i] = zip[tokens[i]]\n\t\treturn tokens\n\n\ttokens = (minmize(split(code)))\n\n\tdef cmp(a, b):\n\t\tif len(a) != len(b): return False\n\t\tfor i in range(len(a)):\n\t\t\tif a[i] != b[i]: return False\n\t\treturn True\n\n\tfinal = []\n\tfor i in range(len(tokens)):\n\t\tp = 0\n\t\tfor j in range(i - 1, -1, -1):\n\t\t\tif len(''.join(tokens[j:i + 1])) > 23:\n\t\t\t\tp = j\n\t\t\t\tbreak\n\n\t\tst = ''\n\t\tif i and (not cmp(tokens[p:i + 1], split(''.join(final[p:i]) + tokens[i]))):\n\t\t\tst += ' '\n\t\tfinal.append(st + tokens[i])\n\tprint(''.join(final))\nmain()"
        _env = {'__name__': '__main__'}
        try:
            exec(compile(_SRC, '<apps_solution>', 'exec'), _env)
        except SystemExit:
            pass
        return sys.stdout.getvalue()
    except Exception:
        return sys.stdout.getvalue()
    finally:
        sys.stdin = _old_stdin
        sys.stdout = _old_stdout
