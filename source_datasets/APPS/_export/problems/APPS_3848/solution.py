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
        _SRC = "3\n\nimport sys\n\n\ndef solve(s, k):\n    l = len(s)\n    for i in range(l-1, -1, -1):\n        prev = s[max(i-2, 0):i]\n        z = s[i] + 1\n        while z in prev:\n            z += 1\n        if z >= k:\n            continue\n        # Gotcha!\n        ret = s[:i] + [z]\n        while len(ret) < l:\n            prev = ret[max(len(ret)-2, 0):len(ret)]\n            z = 0\n            while z in prev:\n                z += 1\n            ret.append(z)\n        return ret\n    return None\n\n\ndef __starting_point():\n    l, k = list(map(int, sys.stdin.readline().split()))\n    s = [ord(c) - ord('a') for c in sys.stdin.readline().strip()]\n    ans = solve(s, k)\n    if ans is None:\n        print('NO')\n    else:\n        print(''.join(chr(ord('a') + x) for x in ans))\n\n__starting_point()"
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
