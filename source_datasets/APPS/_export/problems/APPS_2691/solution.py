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
        _SRC = "# cook your dish here\nn,p = map(int,input().split())\ns = input()\n\nd=s.count('d')\nu = s.count('u')\n\n# c = 1\n# l = 1\n# for i in range(1,n):\n    \n\nif(d<=p or u<=p):\n    print(n)\nelse:\n    if(d>=u):\n        c = 0\n        l = 0\n        i = 0\n        ii = -1\n        pp = p\n        while(i<n):\n            if(s[i] == 'u' and ii == -1):\n                ii = i\n            if(pp == 0 and s[i] == 'u'):\n                c = max(c,l)\n                i = ii\n                ii = -1\n                l = -1\n                pp = p\n            elif(s[i]=='u'):\n                pp-=1\n            # print(l,i,ii)\n            i += 1\n            l += 1\n        print(max(c,l))\n    else:\n        c = 0\n        l = 0\n        i = 0\n        ii = -1\n        pp = p\n        while(i<n):\n            if(s[i] == 'd' and ii == -1):\n                ii = i\n            if(pp == 0 and s[i] == 'd'):\n                c = max(c,l)\n                i = ii\n                ii = -1\n                l = -1\n                pp = p\n            elif(s[i]=='d'):\n                pp-=1\n            # print(l,i,ii)\n            i += 1\n            l += 1\n        print(max(c,l))"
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
