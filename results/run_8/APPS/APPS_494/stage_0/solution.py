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
        _SRC = "\nimport sys\n#sys.stdin=open(\"data.txt\")\ninput=sys.stdin.readline\n\nn,m=map(int,input().split())\n\nl=list(map(int,input().split()))\nfor i in range(len(l)):\n    l[i]-=1\n\nuse=[0]*n\na=[0]*n\nbad=0\n\nfor i in range(len(l)-1):\n    # transfer l[i] to l[i+1]\n    if a[l[i]] and a[l[i]]%n!=(l[i+1]-l[i])%n:\n        bad=1\n        break\n    use[(l[i+1]-l[i])%n]=1\n    a[l[i]]=(l[i+1]-l[i])%n\n    if a[l[i]]==0: a[l[i]]=n\n\nif not bad:\n    # fill in gaps\n    for i in range(n):\n        if a[i]==0:\n            for j in range(1,n+1):\n                if not use[j%n]:\n                    a[i]=j\n                    use[j%n]=1\n                    break\n    if sum(use)==n:\n        print(\" \".join(map(str,a)))\n    else:\n        print(\"-1\")\nelse:\n    print(\"-1\")"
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
