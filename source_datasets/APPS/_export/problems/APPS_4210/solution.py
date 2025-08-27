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
        _SRC = "inp = input().split()\nn = int(inp[0])\nk = int(inp[1])\n\na = input().split()\nfor i in range(n):\n    a[i] = int(a[i])\n\n# End of Input\n\nbank  = {}\n\n# Preparation\nfor i in range(n):\n    arg = (len(str(a[i])),a[i]%k)\n    #print(\"Detect:\",arg)\n    bank[arg] = bank.get(arg,0)+1\n\nans = 0\n# Query\nfor i in range(n):\n    ten = 1\n    for j in range(1,11):\n        ten*=10\n        frontMod = (a[i]*ten)%k\n        #print(\"FRONT MOD:\",frontMod)\n        req = (k-frontMod)%k\n        #print(\"WANT:\",req)\n\n        got = bank.get((j,req),0)\n        ans += got\n\n# Deal with Same Index\nfor i in range(n):\n    cur = str(a[i])\n    cur = cur*2\n    tst = int(cur)\n    if(tst%k==0):\n        ans-=1\n\n# Print Answer\nprint(ans)"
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
