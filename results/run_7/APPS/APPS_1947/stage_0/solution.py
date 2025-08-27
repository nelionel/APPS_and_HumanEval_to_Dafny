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
        _SRC = "# -*- coding: utf-8 -*-\n\nimport math\nimport collections\nimport bisect\nimport heapq\nimport time\nimport itertools\nimport sys\n\n\"\"\"\ncreated by shhuan at 2018/11/10 22:33\n\n\"\"\"\n\n\nN, M, L = list(map(int, input().split()))\nA = [int(x) for x in input().split()]\n\nans = 0\n\ni = 0\nwhile i < N:\n    j = i\n    while j < N and A[j] > L:\n        j += 1\n    if j > i:\n        ans += 1\n        i = j + 1\n    else:\n        i += 1\n\n\nfor mi in range(M):\n    line = input()\n    if len(line) == 1:\n        print(ans)\n    else:\n        t, p, d = list(map(int, line.split()))\n        prev = A[p-1]\n        A[p-1] += d\n        if prev <= L < A[p-1]:\n            if p-2 >= 0 and p < N:\n                if A[p-2] > L and A[p] > L:\n                    ans -= 1\n                elif A[p-2] <= L and A[p] <= L:\n                    ans += 1\n                else:\n                    pass\n            elif p-2 >= 0:\n                if A[p-2] > L:\n                    pass\n                else:\n                    ans += 1\n            elif p < N:\n                if A[p] > L:\n                    pass\n                else:\n                    ans += 1\n            else:\n                ans += 1\n"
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
