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
        _SRC = "def main():\n    ans = 0\n    n = int(input())\n    A = [int(i) for i in input().split()]+[10**9]\n\n    Sum = 0\n    right = 0\n    for left in range(n):\n        while(right<n):\n            if Sum^A[right]  == Sum+A[right]:\n                Sum += A[right]\n                right += 1\n            else:\n                break\n        ans += right-left\n        if left==right:\n            right +=1\n        else:\n            Sum -= A[left]\n    print(ans)\nmain()"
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
