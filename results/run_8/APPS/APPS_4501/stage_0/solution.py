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
        _SRC = "def abc044_c():\n    #\u5024\u5165\u529b\n    _, A = map(int, input().split())\n    X = list(map(lambda x : int(x)-A,input().split()))\n    #\u521d\u671f\u5024\n    d = {0:1}\n    for x in X:\n        for k,v in list(d.items()):\n            d[k + x] = d.get(k + x,0) + v #\u5dee\u5206\u306e\u5408\u8a08\n    ans = d[0] - 1 #\u5dee\u5206\u5408\u8a080\u3067\u521d\u671f\u5024\u3092\u9664\u304f\n    print(ans)\n\ndef __starting_point():\n    abc044_c()\n__starting_point()"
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
