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
        _SRC = "h, w, k = list(map(int, input().split()))\n\nchoco = [list(map(int, list(input()) )) for i in range(h)]\n\nchoco_cumsum = [[0 for i in range(w)] for j in range(h)]\n\nfor i in range(h):\n    choco_cumsum[i][0] = choco[i][0]\n    for j in range(1, w):\n        choco_cumsum[i][j] = choco_cumsum[i][j-1] + choco[i][j]\n\nans = h + w + 1\n\nfor h_cut in range(2**(h-1)):\n    # \u4e0a\u4f4d\u30d3\u30c3\u30c8\u304c\u4e0a\u5074\u30021\u304c\u5207\u308b\u30010\u304c\u5207\u3089\u306a\u3044\n    num_cut_init = bin(h_cut).count(\"1\") # \u7acb\u3063\u3066\u3044\u308b\u30d3\u30c3\u30c8\u306e\u500b\u6570\n    num_cut = num_cut_init\n    w_last_cot_pos = -1\n    valid = True\n\n    temp_list = [0] * (num_cut_init + 1)\n    temp_dict = {}\n    idx = 0\n    temp_dict[0] = idx\n    for i in range(1, h):\n        # print('idx', 2 ** (-i+h-1) )\n        if h_cut & (2 ** (-i+h-1) ):\n            idx += 1\n        # idx += h_cut & (2 ** (h-1) - i)\n        temp_dict[i] = idx\n    # print(temp_dict)\n\n    iw = 0\n    while iw < w:\n\n        for ih in range(h):\n            temp_list[temp_dict[ih]] += choco[ih][iw]\n        # print(iw, temp_list)\n\n        condition = max(temp_list) > k\n        if condition:\n            if w_last_cot_pos < iw-1:\n                # \u3082\u3057\u305d\u3053\u3067\u5207\u3063\u3066k\u3092\u8d85\u3048\u308b\u306a\u3089\u3001\u305d\u306e\u624b\u524d\u3067\u5207\u308b\n                num_cut += 1\n                w_last_cot_pos = iw - 1\n                temp_list = [0] * (num_cut_init + 1)\n                # print('iw: ', iw, 'last: ', w_last_cot_pos)\n\n            else:\n                # 1\u3064\u3057\u304b\u52d5\u304b\u3057\u3066\u306a\u3044\u5834\u5408\u306f\u571f\u53f0\u7121\u7406\u306a\u306e\u3067\u6b21\u306eh_cut\u306b\n                valid = False\n                break\n        \n        else:\n            iw += 1\n    \n    if valid:\n        ans = min(ans, num_cut)\n    # print(num_cut)\n\nprint(ans)\n"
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
