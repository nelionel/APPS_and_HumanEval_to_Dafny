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
        _SRC = "\n# encoding:UTF-8\n# Filename:Base.py\n\nimport sys\nimport random\nimport copy\nfrom itertools import permutations, combinations\nfrom math import sqrt, fabs, ceil\nfrom collections import namedtuple\n\n# ------Util Const--------\n\nin_file_path = \"input.txt\"\noutput_file_path = \"output.txt\"\n\nSUBMIT = True\n\n\ndef get_array(x, initial=None):\n    dimension = len(x)\n    if dimension == 1:\n        return [copy.deepcopy(initial) for _ in range(x[0])]\n    else:\n        return [get_array(x[1:], initial) for _ in range(x[0])]\n\n\ndef read_num(fin, num_type=int):\n    tmp_list = [num_type(x) for x in fin.readline().strip().split()]\n    if len(tmp_list) == 1:\n        return tmp_list[0]\n    else:\n        return tuple(tmp_list)\n\ndef read_num_list(fin, num_type=int):\n    return [num_type(x) for x in fin.readline().strip().split()]\n\n\n# def solve(fin):\n#     n = read_num(fin)\n#     ans_set = None\n#     for i in range(n):\n#         tmp_list = read_num_list(fin)\n#         if ans_set == None:\n#             ans_set = set(tmp_list[1:])\n#         else:\n#             ans_set &= set(tmp_list[1:])\n#\n#     print(' '.join([str(x) for x in ans_set]))\n\n# def solve(fin):\n#     n, m = read_num(fin)\n#     a = [0] * m\n#     b = [0] * int(sqrt(n))\n#     for i in range(1, n + 1):\n#         a[i * i % m] += 1\n#\n#     ans = 0\n#     for x in range(m):\n#         y = (m - x) % m\n#         ans += a[x] * a[y]\n#     print(ans)\n\n# def BFS_count(x, chs, count):\n#     q = []\n#     q.append(x)\n#     while (q)\n#     return count[x]\n\ndef solve(fin):\n    n = read_num(fin)\n    f = read_num_list(fin)\n    new_f = [0] + f\n    for i in range(0, n):\n        new_f[i] -= 1\n    f = new_f\n    # print(f)\n    chs = get_array([n], [])\n    for i, p in enumerate(f):\n        if p >= 0:\n            chs[p].append(i)\n    # print(chs)\n    q = [x for x in range(0, n) if not chs[x]]\n    vis = [0] * n\n    count = [0] * n\n    while q:\n        x = q.pop(0)\n        if not chs[x]:\n            count[x] = 1\n        if f[x] >= 0:\n            vis[f[x]] += 1\n            # print(vis[f[x]], len(chs[f[x]]))\n            if vis[f[x]] == len(chs[f[x]]):\n                q.append(f[x])\n            count[f[x]] += count[x]\n\n\n    # print(chs)\n    count = sorted(count)\n    print(' '.join([str(x) for x in count]))\n\ndef __starting_point():\n    if SUBMIT:\n        solve(sys.stdin)\n    else:\n        solve(open(in_file_path, 'r'))\n\n__starting_point()"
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
