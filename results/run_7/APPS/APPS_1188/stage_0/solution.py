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
        _SRC = "n = int(input())\n\na = sorted(list(map(int, input().split())))\n\n\n\nmaxe = max(a)\n\ncnt = []\n\ncur, k, i = 1, 0, 0\n\n\n\nwhile i < n:\n\n    cnt.append(0)\n\n    while i < n and a[i] < cur:\n\n        cnt[2 * k] += 1\n\n        i += 1\n\n    cnt.append(0)\n\n    while i < n and a[i] == cur:\n\n        cnt[2 * k + 1] += 1\n\n        i += 1\n\n    k += 1\n\n    cur *= 2\n\ncnt.append(0)\n\ncnt.append(0)\n\nmaxe = len(cnt) - 1\n\n\n\nmaxk = cnt[1]\n\nwas = False\n\nfor l in range(maxk):\n\n    cur = 1\n\n    while cnt[cur] > 0:\n\n        cnt[cur] -= 1\n\n        cur += 2\n\n    cnt[cur] -= 1\n\n    cursum = 0\n\n    ok = True\n\n    for t in range(maxe, 0, -1):\n\n        cursum += cnt[t]\n\n        if cursum > 0:\n\n            ok = False\n\n            break\n\n    if ok:\n\n        print(l + 1, end=\" \")\n\n        was = True\n\n\n\nif not was:\n\n    print(-1)\n\n\n\n# Made By Mostafa_Khaled"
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
