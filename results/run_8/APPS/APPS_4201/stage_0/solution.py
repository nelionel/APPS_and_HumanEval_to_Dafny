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
        _SRC = "h,w,k = list(map(int,input().split()))\nc_list = []\nfor i in range(h):\n  c_list.append(list(str(input())))\nh_TF_list = []\nw_TF_list = []\nfor i in range(2**h):\n  p_m_list = [False for i in range(h)]\n  for j in range(h):\n    if ((i >>j) & 1):\n      p_m_list[j] = True\n  h_TF_list.append(p_m_list)\nfor i in range(2**w):\n  p_m_list = [False for i in range(w)]\n  for j in range(w):\n    if ((i >>j) & 1):\n      p_m_list[j] = True\n  w_TF_list.append(p_m_list)\ncount = 0\nfor h_list in h_TF_list:\n  for w_list in w_TF_list:\n    p = 0\n    for i in range(h):\n      for j in range(w):\n        if c_list[i][j] == \"#\" and h_list[i] == True and w_list[j] == True:\n          p += 1\n    if p == k:\n      count += 1\nprint(count)\n"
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
