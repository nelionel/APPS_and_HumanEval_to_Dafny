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
        _SRC = "n, k = map(int, input().split())\na = list(map(int, input().split()))\n\ncnt = {}\nfor elem in a:\n    if elem in cnt:\n        cnt[elem] += 1\n    else:\n        cnt[elem] = 1\ncnt = sorted(list(cnt.items()))\nfor i in range(len(cnt)):\n    cnt[i] = list(cnt[i])\nleft = 0\nright = len(cnt) - 1\nwhile k > 0:\n    if k < cnt[left][1] and k < cnt[right][1]:\n        break\n    if left == right:\n        break\n    if cnt[left][1] <= cnt[right][1]:\n        if k >= cnt[left][1] * (cnt[left + 1][0] - cnt[left][0]):\n            k -= cnt[left][1] * (cnt[left + 1][0] - cnt[left][0])\n            cnt[left + 1][1] += cnt[left][1]\n            left += 1\n        else:\n            cnt[left][0] += k // cnt[left][1]\n            k = 0\n    else:\n        if k >= cnt[right][1] * (cnt[right][0] - cnt[right - 1][0]):\n            k -= cnt[right][1] * (cnt[right][0] - cnt[right - 1][0])\n            cnt[right - 1][1] += cnt[right][1]\n            right -= 1\n        else:\n            cnt[right][0] -= k // cnt[right][1]\n            k = 0\nprint(cnt[right][0] - cnt[left][0])"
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
