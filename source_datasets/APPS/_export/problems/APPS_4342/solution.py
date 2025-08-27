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
        _SRC = "import sys\n\n\nn = int(input())\na = [int(t) for t in input().split(' ')]\nmx = [[] for _ in range(n)]\n\nlines = sys.stdin.readlines()\nfor i in range(n-1):\n    v1, v2 = (int(t) - 1 for t in lines[i].split(' '))\n    mx[v1].append(v2)\n    mx[v2].append(v1)\n\ncount = [[0, 0] for _ in range(n)]\n\ntotal = [a.count(1), a.count(2)]\nanswer = 0\n\nOBSERVE = 0\nCHECK = 1\n\nstack = [(OBSERVE, 0, -1)]\nwhile len(stack):\n    state, v, from_ = stack.pop()\n    if state == OBSERVE:\n        stack.append((CHECK, v, from_))\n        for nv in mx[v]:\n            if nv != from_:\n                stack.append((OBSERVE, nv, v))\n    else:\n        for nv in mx[v]:\n            if nv != from_:\n                if count[nv][0] == total[0] and count[nv][1] == 0 or count[nv][1] == total[1] and count[nv][0] == 0:\n                    answer += 1\n                count[v][0] += count[nv][0]\n                count[v][1] += count[nv][1]\n\n        if a[v] != 0:\n            count[v][a[v]-1] += 1\n\nprint(answer)\n"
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
