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
        _SRC = "import sys\ninput=sys.stdin.readline\nfrom collections import defaultdict\n\ndef solve(n,A):\n    d=defaultdict(int)\n    for a in A:\n        d[a]+=1\n    flag=True\n    for v in d.values():\n        if v%2!=0:\n            flag=False\n            break\n    return bool(n%2)^flag\n\ndef main():\n    t=int(input())\n    for _ in range(t):\n        n=int(input())\n        A=list(map(int,input().split()))\n        judge=solve(n,A)\n        print('Second' if judge else 'First')\n    \ndef __starting_point():\n    main()\n__starting_point()"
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
