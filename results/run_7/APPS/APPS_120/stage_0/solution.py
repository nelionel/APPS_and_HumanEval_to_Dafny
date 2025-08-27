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
        _SRC = "\nimport sys\n#sys.stdin=open(\"data.txt\")\ninput=sys.stdin.readline\n\nn=int(input())\nif n%4: print(\"===\")\nelse:\n    t=input().strip()\n    a=[n//4]*4\n    for i in t:\n        if i=='A': a[0]-=1\n        elif i=='C': a[1]-=1\n        elif i=='G': a[2]-=1\n        elif i=='T': a[3]-=1\n    if min(a)<0: print(\"===\")\n    else:\n        out=[]\n        for i in t:\n            if i=='?':\n                if a[0]:\n                    out.append('A')\n                    a[0]-=1\n                elif a[1]:\n                    out.append('C')\n                    a[1]-=1\n                elif a[2]:\n                    out.append('G')\n                    a[2]-=1\n                elif a[3]:\n                    out.append('T')\n                    a[3]-=1\n            else: out.append(i)\n        print(\"\".join(out))\n"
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
