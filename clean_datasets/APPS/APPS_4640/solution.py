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
        _SRC = "import bisect\n\ndef solve(n,x_coords,y_coords,k,ans):\n    x_coords.sort()\n    dp = []\n    for i in range(n):\n        x = x_coords[i]\n        index = bisect.bisect(x_coords,x+k)-1\n        dp.append(index-i+1)\n\n    dp_max = []\n    for i in reversed(dp):\n        if not dp_max:\n            dp_max.append(i)\n        else:\n            dp_max.append(max(dp_max[-1],i))\n\n    dp_max.reverse()\n    max_val = 0\n    for i in range(n):\n        x = x_coords[i]\n        index = bisect.bisect(x_coords,x+k)-1\n        val = index-i+1\n        if index+1 < n:\n            val += dp_max[index+1]\n\n        max_val = max(max_val,val)\n\n    ans.append(str(max_val))\n\ndef main():\n    t = int(input())\n    ans = []\n    for i in range(t):\n        n,k = list(map(int,input().split()))\n        x_coords = list(map(int,input().split()))\n        y_coords = list(map(int,input().split()))\n        solve(n,x_coords,y_coords,k,ans)\n\n    print('\\n'.join(ans))\n\n    \nmain()\n"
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
