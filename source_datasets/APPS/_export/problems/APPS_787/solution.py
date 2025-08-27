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
        _SRC = "import sys\n\n#fin = open(\"input.txt\", 'r')\nfin = sys.stdin\n\nn = int(fin.readline())\ns = fin.readline().strip()\ni = 1\ncur = 0\nused = {c: False for c in \"qwertyuiopasdfghjklzxcvbnm\"}\nstarts = [0]\nused[s[0]] = True\nwhile i < len(s) and cur < n - 1:\n    if not used[s[i]]:\n        used[s[i]] = True\n        starts.append(i)\n        cur += 1\n    i += 1\nif cur < n - 1:\n    print(\"NO\")\nelse:\n    print(\"YES\")\n    starts.append(len(s))\n    for i in range(len(starts) - 1):\n        print(s[starts[i]:starts[i + 1]])\n"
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
