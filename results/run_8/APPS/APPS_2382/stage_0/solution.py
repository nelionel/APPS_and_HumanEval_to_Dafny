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
        _SRC = "def main():\n    N = int(input())\n    S = list(map(int, input().split()))\n    INF = float('inf')\n\n    S.sort()\n\n    parents = [S[-1]]\n    S[-1] = INF\n\n    for _ in range(N):\n        checking = 2\n        parents.sort(reverse=True)\n        for i in parents[:]:\n            while True:\n                if S[-checking] < i:\n                    parents.append(S[-checking])\n                    S[-checking] = INF\n                    break\n                else:\n                    checking += 1\n                if checking == 2 ** N + 1:\n                    print('No')\n                    return\n    else:\n        print('Yes')\n\n\ndef __starting_point():\n    main()\n__starting_point()"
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
