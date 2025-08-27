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
        _SRC = "#\u96e3\u3057\u304f\u8003\u3048\u3059\u304e\u3066\u3044\u305f\n#\u3053\u3046\u3044\u3046\u554f\u984c\u306f\u6700\u5f8c\u3069\u3046\u306a\u308b\u304b\u3092\u8003\u3048\u308b\n#\u6700\u5f8c\u306f\u7d50\u5c40\u4e00\u756a\u6700\u5f8c\u306e\u30ab\u30fc\u30c9\u3092\u5fc5\u305a\u5f15\u304f\u3053\u3068\u306b\u306a\u308b\n#\u305d\u306e\u30ab\u30fc\u30c9\u3092\u3069\u3061\u3089\u304c\u5f15\u304f\u306e\u304b\n#\u5148\u653b\u304c\u5727\u5012\u7684\u6709\u5229\n\nn,z,w=map(int,input().split())\na=list(map(int,input().split()))\nif len(a)==1:\n    print(abs(a[-1]-w))\nelse:\n    print(max(abs(a[-1]-w),abs(a[-1]-a[-2])))"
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
