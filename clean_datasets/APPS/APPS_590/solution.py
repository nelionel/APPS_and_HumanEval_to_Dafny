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
        _SRC = "n = int(input())\na = list(map(int, input().split()))\n\nnums = [False for i in range(200010)]\nmust = [False for i in range(200010)]\ncounter = dict()\nnow_num = 0\n\n\ndef inc():\n    nonlocal now_num\n    now_num += 1\n    while nums[now_num - 1]:\n        now_num += 1\n\n\nfor el in a:\n    if nums[el - 1]:\n        counter[el] += 1\n    else:\n        counter[el] = 1\n    nums[el - 1] = True\n\ninc()\n\nans = []\nc = 0\n\nfor el in a:\n    if counter[el] > 1:\n        counter[el] -= 1\n        if now_num < el:\n            ans.append(now_num)\n            c += 1\n            inc()\n        else:\n            if must[el - 1] == False:\n                ans.append(el)\n                must[el - 1] = True\n            else:\n                ans.append(now_num)\n                c += 1\n                inc()\n    else:\n        if must[el - 1] == False:\n            ans.append(el)\n        else:\n            ans.append(now_num)\n            c += 1\n            inc()\n\nprint(c)\nprint(' '.join(str(el) for el in ans))\n"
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
