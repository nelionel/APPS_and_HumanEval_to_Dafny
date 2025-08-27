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
        _SRC = "def main():\n    import sys\n    \n    n, t, s1, s2 = sys.stdin.read().split()\n    n, t = int(n), int(t)\n    \n    result = [-1] * n\n    rest = n - t\n    for i in range(n):\n        if rest == 0: break\n        if s1[i] == s2[i]:\n            result[i] = s1[i]\n            rest -= 1\n    k = rest\n    for i in range(n):\n        if k == 0: break\n        if result[i] == -1:\n            result[i] = s1[i]\n            k -= 1\n    k = rest\n    for i in range(n):\n        if k == 0: break\n        if result[i] == -1:\n            result[i] = s2[i]\n            k -= 1    \n    if k > 0:\n        print(-1)\n        return\n    for i in range(n):\n        if result[i] == -1:\n            for j in range(ord('a'), ord('a') + 4):\n                if chr(j) != s1[i] and chr(j) != s2[i]:\n                    result[i] = chr(j)\n                    break\n    \n    sys.stdout.write(''.join(result))\n    \nmain()"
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
