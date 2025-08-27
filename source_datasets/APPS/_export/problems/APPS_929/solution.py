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
        _SRC = "from sys import stdin\ndef main():\n    #\u5165\u529b\n    readline=stdin.readline\n    h,w=map(int,readline().split())\n    a=[list(map(int,readline().split())) for _ in range(h)]\n\n    i=0\n    j=0\n    n=0\n    ans=[]\n    while True:\n        if i%2==0:\n            if j<w-1:\n                if a[i][j]%2==1:\n                    n+=1\n                    ans.append([i+1,j+1,i+1,j+2])\n                    a[i][j+1]+=1\n                j+=1\n            elif j==w-1:\n                if i<h-1:\n                    if a[i][j]%2==1:\n                        n+=1\n                        ans.append([i+1,j+1,i+2,j+1])\n                        a[i+1][j]+=1\n                    i+=1\n                else:\n                    break\n        else:\n            if j>0:\n                if a[i][j]%2==1:\n                    n+=1\n                    ans.append([i+1,j+1,i+1,j])\n                    a[i][j-1]+=1\n                j-=1\n            elif j==0:\n                if i<h-1:\n                    if a[i][j]%2==1:\n                        n+=1\n                        ans.append([i+1,j+1,i+2,j+1])\n                        a[i+1][j]+=1\n                    i+=1\n                else:\n                    break\n\n    print(n)\n    for i in range(n):\n        print(*ans[i])\n\ndef __starting_point():\n    main()\n__starting_point()"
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
