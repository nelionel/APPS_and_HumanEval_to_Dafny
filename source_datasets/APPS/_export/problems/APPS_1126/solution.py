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
        _SRC = "import sys\nimport numpy as np\nimport math\nimport collections\nimport copy\nimport decimal\nfrom collections import deque \nfrom functools import reduce\nfrom itertools import product\nfrom itertools import combinations\nN, X, M = list(map(int, input().split()))\n\n# X^2\u304cM\u3088\u308a\u5927\u304d\u3044\u5834\u5408\u306fM\u3067\u5272\u3063\u305f\u4f59\u308a\u3001\u5c0f\u3055\u3051\u308c\u3070\u305d\u306e\u307e\u307e\u3092\u8fd4\u5374\ndef f(X, M):\n    if X**2 >= M:\n        return X**2 % M\n    else:\n        return X**2\n\nappear = np.full(M, -1)\nseq = []\nfx = X\nappear[fx] = 0\nseq.append(fx)\nfor i in range(1, N):\n    fx = f(fx, M)\n#     print(fx, appear[fx])\n    if appear[fx] != -1:\n        loop_st = appear[fx]\n        loop_en = i\n        break\n    seq.append(fx)\n    appear[fx] = i\nseq.insert(0, 0)\nseq_sum = np.cumsum(seq)\n\nif N <= len(seq)-1 :\n    print((seq_sum[N]))\nelse:\n    # \u30eb\u30fc\u30d7\u306e\u524d\u307e\u3067\n    lp_b = seq_sum[loop_st-1]\n    # \u30eb\u30fc\u30d7\u3057\u3066\u3044\u308b\u500b\u6570\u3092\u6c42\u3081\u308b\n    loop_num = (len(seq_sum)-1) - loop_st\n    # \u5546\u306f\u30eb\u30fc\u30d7\u56de\u6570\u3001\u4f59\u308a\u306f\u30eb\u30fc\u30d7\u3057\u304d\u3089\u306a\u304b\u3063\u305f\u5206\n    qu = (N-(loop_st)) // loop_num\n    mo = (N-(loop_st)) % loop_num\n    # \u30eb\u30fc\u30d7\u3057\u305f\u5206\u3060\u3051\u304b\u3051\u308b\n    lp_sum = (seq_sum[-1] - seq_sum[loop_st]) * qu\n    # \u6700\u5f8c\u306e\u4f59\u308a\u306e\u90e8\u5206\u3092\u52a0\u7b97\n    lp_en = seq_sum[loop_st+mo] - seq_sum[loop_st-1]\n    print((lp_b+lp_sum+lp_en))\n    \n"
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
