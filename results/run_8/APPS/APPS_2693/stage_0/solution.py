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
        _SRC = "# cook your dish here\ndef findCombo(s,p,k):\n    if k==1:\n        if s==p:\n            return [s]\n        else:\n            return []\n    else:\n        for i in range(1,s):\n            if(p%i==0) and i<s:\n                ans=findCombo(s-i,p//i,k-1)\n                if len(ans)!=0:\n                    ans.append(i)\n                    return ans \n        return []\ntry:\n    s,p,k = map(int,input().split())\n    ans=findCombo(s,p,k)\n    if len(ans)==0:\n        print(\"NO\")\n    else:\n        print(*ans)\n\nexcept:\n    pass"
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
