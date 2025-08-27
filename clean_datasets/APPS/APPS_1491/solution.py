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
        _SRC = "n = int(input())\n\ncandies = list(map(int, input().strip().split()))\n\ndef intkoren(n):\n    k = int(n**0.5)\n    while (k+1)*(k+1) <= n:\n        k += 1\n    while k*k > n:\n        k -= 1\n    return k\n\ncnt1 = 0\ncnt2 = 0\nnew = []\nfor e in candies:\n    u = intkoren(e)\n    if e == 0:\n        new.append((2,1))\n        cnt1 += 1\n    elif u*u == e:\n        new.append((1,1))\n        cnt1 += 1\n    else:\n        mini = min(e - u*u, (u+1)*(u+1)-e)\n        new.append((mini, -1))\n        cnt2 += 1\n\nnew.sort()\n\n#print(new, cnt1,cnt2)\n\ncount = 0\nif cnt1 >= cnt2:\n    todo = (cnt1 - cnt2)//2\n    for steps, v in new:\n        if todo == 0:\n            break\n        if v == 1:\n            count += steps\n            todo -= 1\nelse:\n    todo = (cnt2 - cnt1)//2\n    for steps,v in new:\n        if todo == 0:\n            break\n        if v == -1:\n            count += steps\n            todo -= 1\nprint(count)\n"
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
