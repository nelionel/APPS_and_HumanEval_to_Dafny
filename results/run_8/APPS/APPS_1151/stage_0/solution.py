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
        _SRC = "def read_data():\n    n, m = map(int, input().strip().split())\n    a = list(map(int, list(input().strip().split())))\n    return n, m, a\n\ndef find(start,end,v):\n    mid = int((start + end) / 2)\n    if start == end:\n        return start\n    if end - start == 1:\n        if a[end] <= v:\n            return end\n        else:\n            return start\n    if a[mid] == v:\n        return mid\n    if a[mid] > v:\n        return find(start,mid,v)\n    else:\n        return find(mid,end,v)\n\ndef solve():\n    val = -1\n    for i in range(0,len(a)-2):\n        pos = find(i+2,len(a)-1,a[i]+m)\n        if a[pos] <= a[i] + m:\n            if (a[pos] - a[i+1]) / (a[pos] - a[i]) > val:\n                val = (a[pos] - a[i+1]) / (a[pos] - a[i])\n    return val\n\nn, m, a = read_data()\nprint(solve())"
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
