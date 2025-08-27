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
        _SRC = "from collections import defaultdict\n\ndef solve(n, k):\n    as_bin = bin(n)[2:]\n    cnt = defaultdict(int)\n    cnt.update({i : 1 for i, b in enumerate(reversed(as_bin)) if b == '1'})\n    curr_len = len(cnt)\n    curr_pow = len(as_bin) - 1\n\n    if curr_len > k:\n        return None\n\n    while True:\n        new_len = curr_len + cnt[curr_pow]\n        if new_len > k:\n            break\n        cnt[curr_pow - 1] += 2 * cnt[curr_pow]\n        del cnt[curr_pow]\n        curr_pow -= 1\n        curr_len = new_len\n\n    i = min(cnt.keys())\n    while curr_len < k:\n        cnt[i] -= 1\n        cnt[i - 1] += 2\n        curr_len += 1\n        i -= 1\n\n    ans = []\n    for i in sorted(list(cnt.keys()), reverse=True):\n        ans.extend([i] * cnt[i])\n    return ans\n\nn, k = [int(v) for v in input().split()]\nans = solve(n, k)\n\nif ans is None:\n    print('No')\nelse:\n    print('Yes')\n    print(' '.join(str(c) for c in ans))\n"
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
