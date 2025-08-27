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
        _SRC = "def solve(a, e):\n\tif not a[e]:\n\t\treturn False, []\n\ta = list(a[::])\n\tans = [e]\n\ta[e] -= 1\n\tfor i in range(sum(a)):\n\t\tif ans[-1] - 1 >= 0 and a[ans[-1] - 1] > 0:\n\t\t\tv = ans[-1] - 1\n\t\t\tans.append(v)\n\t\t\ta[v] -= 1\n\t\telif ans[-1] + 1 <= 3 and a[ans[-1] + 1] > 0:\n\t\t\tv = ans[-1] + 1\n\t\t\tans.append(v)\n\t\t\ta[v] -= 1\n\t\telse:\n\t\t\treturn False, []\n\treturn True, ans\n\ndef main():\n\ta = list(map(int, input().split()))\n\tfor i in range(4):\n\t\tr, b = solve(a, i)\n\t\tif r:\n\t\t\tprint('YES')\n\t\t\tprint(*b)\n\t\t\treturn\n\tprint('NO')\n\nmain()\n"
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
