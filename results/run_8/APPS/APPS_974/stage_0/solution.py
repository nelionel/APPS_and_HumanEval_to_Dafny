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
        _SRC = "import sys\n\ndef main():\n    n = int(input())\n    n = n*2\n    u = 0\n    res = 0\n    x = []\n    for i in range(n):\n        s = sys.stdin.readline()\n        if s[0] == 'r':\n            u+=1\n            if len(x)==0:\n                continue\n            if x[-1] == u:\n                x.pop()\n            else:\n                x = []\n                res +=1\n        else:\n            a,b = s.split()\n            x.append(int(b))\n    print(res)\n\n\nmain()"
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
