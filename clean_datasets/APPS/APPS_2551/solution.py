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
        _SRC = "import sys\ndef input():\n\treturn sys.stdin.readline()[:-1]\nfrom bisect import bisect\n\ndef ctoi(c):\n\treturn ord(c) - ord(\"a\")\n\tprint(ans)\n\nT = int(input())\nfor _ in range(T):\n\ts = input()\n\tt = input()\n\tif not (set(s) >= set(t)):\n\t\tprint(-1)\n\telse:\n\t\talph = [[] for _ in range(26)]\n\t\tfor i in range(len(s)):\n\t\t\talph[ctoi(s[i])].append(i)\n\t\tfor a in alph:\n\t\t\tif a:\n\t\t\t\ta.append(a[0] + len(s))\n\t\t#print(alph)\n\t\tcur = len(s)-1\n\t\tans = 0\n\t\tfor i in range(len(t)):\n\t\t\tind = bisect(alph[ctoi(t[i])], cur)\n\t\t\tans += alph[ctoi(t[i])][ind] - cur\n\t\t\tcur = alph[ctoi(t[i])][ind] % len(s)\n\t\tprint(-(-ans//len(s)))\n"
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
