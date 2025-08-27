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
        _SRC = "import sys\nimport math\n\ndef main(arr):\n ans=2\n if len(arr)<2:\n  return 4-len(arr)\n set_arr=set(arr)\n for i in range(len(arr)):\n  for j in range(i+1,len(arr)):\n   need=2\n   x1,y1=arr[i]\n   x2,y2=arr[j]\n   xc = (x1 + x2)/2  ;  yc = (y1 + y2)/2  ;    \n   xd = (x1 - x2)/2  ;  yd = (y1 - y2)/2  ;    \n\n   x3 = xc - yd  ;  y3 = yc + xd;    \n   x4 = xc + yd  ;  y4 = yc - xd;    \n   if (x3,y3) in set_arr:\n    need-=1 \n   if (x4,y4) in set_arr:\n    need-=1\n   ans=min(ans,need)\n return ans\n\narr=[]\nfor i in range(int(input())):\n arr.append(tuple(map(int,input().split())))\nprint(main(arr))\n \n \n    \n\n"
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
