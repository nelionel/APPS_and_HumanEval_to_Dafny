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
        _SRC = "# b\u3092\u5fc5\u8981\u306a\u3060\u3051(stride\u306e\u5206)\u53f3\u306b\u305a\u3089\u305b\u3070\u3088\u3044\ndef main():\n    n = int(input())\n    a = list(map(int, input().split()))\n    b = list(map(int, input().split()))\n\n    ai, bi = 0, 0\n    stride = 0\n    while ai < n and bi < n:\n        ax, bx = a[ai], b[bi]\n        if ax == bx:\n            cnt = 2\n\n            ai += 1\n            while ai < n and a[ai] == ax:\n                cnt += 1\n                ai += 1\n\n            bi_copy = bi\n            bi += 1\n            while bi < n and b[bi] == bx:\n                cnt += 1\n                bi += 1\n\n            if cnt > n:\n                print('No')\n                return\n\n            if stride < ai - bi_copy:\n                stride = ai - bi_copy\n\n        elif ax < bx:\n            ai += 1\n        else:\n            bi += 1\n\n    print('Yes')\n    print(' '.join(map(str, b[n-stride:] + b[:n-stride])))\n\nmain()"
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
