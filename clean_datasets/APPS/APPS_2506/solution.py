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
        _SRC = "import sys\nimport bisect\ninput = sys.stdin.readline\n\n\ndef main():\n    n, m = list(map(int, input().split()))\n    a = list(map(int, input().split()))\n    a.sort()\n    \n    l, r = -1, 10**6\n    while r-l > 1:\n        k = (r+l)//2\n        count = 0\n        for i in range(n):\n            count += n-bisect.bisect_left(a, k-a[i])\n        \n        if count > m:\n            l = k\n        else:\n            r = k\n    ans = 0\n    count = 0\n    b = [0]*(n+1)\n    for i in range(n):\n        b[i+1] += b[i]+a[i]\n    for i in range(n):\n        index = bisect.bisect_left(a, r-a[i])\n        ans += b[n]-b[index]+a[i]*(n-index)\n        count += n-index\n    \n    if count < m:\n        ans += (m-count)*l\n    \n    print(ans)\n    \n    \n    \n    \ndef __starting_point():\n    main()\n\n__starting_point()"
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
