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
        _SRC = "import sys\n\nn, k = map(int, input().split())\na = list(map(int, input().split()))\n\ncur_max = 0\nlast_max = 1\nlast = dict()\nzeros = []\n\nfor i in range(len(a))[::-1]:\n    if a[i] == 0:\n        zeros.append(i)\n    elif a[i] not in last:\n        last[a[i]] = i\n\nstack = []\n\nfor i in range(len(a)):\n    if a[i] == 0:\n        a[i] = max(cur_max, 1)\n    elif a[i] > cur_max and last[a[i]] != i:\n        stack.append(cur_max)\n        cur_max = a[i]\n    elif cur_max != 0 and i == last[cur_max]:\n        cur_max = stack.pop()\n    elif a[i] < cur_max:\n        print(\"NO\")\n        return\n\nif k > max(a):\n    if zeros:\n        print(\"YES\")\n        a[zeros[0]] = k\n        print(*a)\n    else:\n        print(\"NO\")\nelif k == max(a):\n    print(\"YES\")\n    print(*a)\nelif k < max(a):\n    print(\"NO\")"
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
