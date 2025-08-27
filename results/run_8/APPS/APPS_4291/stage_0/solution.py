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
        _SRC = "\ndef main():\n    N, Q = map(int,input().split())\n    S = str(input())\n\n    sum_array = [0] * 100000\n\n    i = 0\n    while i < len(S):\n        if S[i] == 'A' and ((i + 1) < len(S)) and S[i + 1] == 'C':\n            sum_array[i] = 1\n            i += 2\n        else:\n            i += 1\n\n    sum = 0\n    for i in range(N):\n        sum += sum_array[i]\n        sum_array[i] = sum\n\n    #print(\"\")\n    #print(sum_array)\n\n    ans_array = [0] * Q\n    for q in range(Q):\n        l, r = map(int,input().split())\n\n        l_sum = sum_array[l-1]\n        if l == 1:\n            l_sum = 0\n        elif sum_array[l-2] != l_sum:\n            l_sum = sum_array[l-2]\n\n        r_sum = sum_array[r-1]\n        if  sum_array[r-2] != r_sum:\n            r_sum = sum_array[r-2]\n\n        ans_array[q] = r_sum - l_sum\n    \n    for ans in ans_array:\n        print(ans)\n\ndef __starting_point():\n    main()\n__starting_point()"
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
