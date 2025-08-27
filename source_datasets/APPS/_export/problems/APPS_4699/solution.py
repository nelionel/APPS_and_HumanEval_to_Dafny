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
        _SRC = "import itertools\n\ndef cal(N, target_num, keta):\n    answer = float('inf')\n    for p in itertools.product(target_num, repeat=keta):\n        temp = 0\n        for i, num in enumerate(p):\n            temp += num * 10**i\n            \n        if temp >= N:\n            answer = min(answer, temp)\n\n    return answer\n\ndef __starting_point():\n    N, K = map(int, input().split()) # N\u5186\u306e\u54c1\u7269\u3001K\u500b\u306e\u5acc\u3044\u306a\u6570\u5b57\n    D = set(list(map(int, input().split()))) # \u5acc\u3044\u306a\u6570\u5b57\u306e\u30ea\u30b9\u30c8\n    base = set(range(10))\n\n    target_num = base - D\n    keta = len(str(N))\n\n    answer = min(cal(N, target_num, keta), cal(N, target_num, keta+1))\n\n    print(answer)\n__starting_point()"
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
