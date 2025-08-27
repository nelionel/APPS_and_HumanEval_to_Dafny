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
        _SRC = "3\n\nszs = ['S', 'M', 'L', 'XL', 'XXL', 'XXXL']\nd = {'S':0, 'M':1, 'L':2, 'XL':3, 'XXL':4, 'XXXL':5}\nneigh = [[] for i in range(5)]\n\nof = list(map(int, input().split()))\nn = int(input())\nans = ['' for i in range(n)]\nfor i in range(n):\n    t = input()\n    if ',' in t:\n        neigh[d[t.split(',')[0]]].append(i)\n    else:\n        of[d[t]] -= 1\n        ans[i] = t\n\nfor i in range(6):\n    if of[i] < 0:\n        print(\"NO\")\n        return\n    if i > 0:\n        while len(neigh[i - 1]) and of[i] > 0:\n            ans[neigh[i - 1][-1]] = szs[i]\n            neigh[i - 1].pop()\n            of[i] -= 1\n    if i < 5:\n        while len(neigh[i]) and of[i] > 0:\n            ans[neigh[i][-1]] = szs[i]\n            neigh[i].pop()\n            of[i] -= 1\n\n\nif sum([len(neigh[i]) for i in range(5)]) != 0:\n    print(\"NO\")\nelse:\n    print(\"YES\")\n    print(\"\\n\".join(ans))\n"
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
