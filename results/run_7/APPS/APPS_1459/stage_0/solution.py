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
        _SRC = "def calc_shortest(N, D, s1, s2):\n    #D[1:3] = D[1]+D[2] = d_2+d_3 = distance between Station 2 and Station 4\n    if s1 == s2:\n        return 0\n    elif s1 < s2:\n        s1_index = s1-1\n        s2_index = s2-1\n    else:\n        s1_index = s2-1\n        s2_index = s1-1\n\n    #print(\"s1:\"+str(s1_index)+\" s2:\"+str(s2_index))\n    path1 = sum(D[s1_index:s2_index])\n    path2 = sum(D)-path1\n\n    if path1 < path2:\n        return path1\n    else:\n        return path2\n\nN = [int(i) for i in input().strip().split()][0]\nD = [int(i) for i in input().strip().split()]\ns1, s2 = [int(i) for i in input().strip().split()]\nprint(calc_shortest(N, D, s1, s2))\nreturn"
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
