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
        _SRC = "# \u9ad8\u6a4b\u541b\u306f\u30bf\u30c3\u30d7\u30c0\u30f3\u30b9\u3092\u3059\u308b\u3053\u3068\u306b\u3057\u307e\u3057\u305f\u3002\u30bf\u30c3\u30d7\u30c0\u30f3\u30b9\u306e\u52d5\u304d\u306f\u6587\u5b57\u5217 S \u3067\u8868\u3055\u308c\u3001 S \u306e\u5404\u6587\u5b57\u306f L, R, U, D \u306e\u3044\u305a\u308c\u304b\u3067\u3059\u3002\n# \u5404\u6587\u5b57\u306f\u8db3\u3092\u7f6e\u304f\u4f4d\u7f6e\u3092\u8868\u3057\u3066\u304a\u308a\u3001 1 \u6587\u5b57\u76ee\u304b\u3089\u9806\u756a\u306b\u8e0f\u3093\u3067\u3044\u304d\u307e\u3059\u3002 S \u304c\u4ee5\u4e0b\u306e 2 \u6761\u4ef6\u3092\u6e80\u305f\u3059\u3068\u304d\u3001\u307e\u305f\u305d\u306e\u6642\u306b\u9650\u308a\u3001 S \u3092\u300c\u8e0f\u307f\u3084\u3059\u3044\u300d\u6587\u5b57\u5217\u3068\u3044\u3044\u307e\u3059\u3002\n# \u5947\u6570\u6587\u5b57\u76ee\u304c\u3059\u3079\u3066 R, U, D \u306e\u3044\u305a\u308c\u304b\u3002 \u5076\u6570\u6587\u5b57\u76ee\u304c\u3059\u3079\u3066 L, U, D \u306e\u3044\u305a\u308c\u304b\u3002 S \u304c\u300c\u8e0f\u307f\u3084\u3059\u3044\u300d\u6587\u5b57\u5217\u306a\u3089 Yes \u3092\u3001\u305d\u3046\u3067\u306a\u3051\u308c\u3070 No \u3092\u51fa\u529b\u3057\u3066\u304f\u3060\u3055\u3044\u3002\n\n\nS = str(input())\n\nif 'L' in S[0::2] or 'R' in S[1::2]:\n        print('No')\n\nelse:\n    print('Yes')"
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
