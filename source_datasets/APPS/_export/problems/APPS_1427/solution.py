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
        _SRC = "n=int(input())\na=[int(x) for x in input().rstrip().split()]\n\nnow=1\nmod=10**9+7\ndef lcm(a,b):#\u6700\u5c0f\u516c\u500d\u6570\n    ori_a=a\n    ori_b=b\n    while b!=0:\n        a,b=b,a%b\n    return (ori_a*ori_b)//a\n  \nfor i in a:\n  now=lcm(i,now)\n# print(now)\nprint((sum([now//i for i in a])%mod))\n  \n"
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
