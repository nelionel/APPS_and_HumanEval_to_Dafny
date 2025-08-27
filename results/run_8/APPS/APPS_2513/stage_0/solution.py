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
        _SRC = "import copy\nn = int(input())\ns = input()\ns += s[0]+s[1]\n\nkouho = ['SS','SW','WS','WW']\n\nfor x in kouho:\n    ans = copy.deepcopy(x)\n    for i in range(1,n+1):\n        if (s[i]=='o' and ans[i]=='S') or (s[i]=='x' and ans[i]=='W'):\n            if ans[i-1]=='S':\n                ans+= 'S'\n            else:\n                ans+='W'\n        else:\n            if ans[i-1]=='S':\n                ans+='W'\n            else:\n                ans+='S'\n    #\u5186\u74b0\u6210\u3057\u3066\u308b\u306e\u3067\u6b63\u3057\u3051\u308c\u3070\u982d\u4e8c\u500b\u3068\u5f8c\u308d2\u500b\u306f\u540c\u3058\u306b\u306a\u308b\u306f\u305a\n    if ans[-2:]==x:\n       print(ans[:n])\n       return\nprint(-1)"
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
