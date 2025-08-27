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
        _SRC = "n = int(input())\nw = list(map(int,input().split()))\n# s1\u3068s2\u306e\u5dee\u306e\u7d76\u5bfe\u5024\u3092\u30ea\u30b9\u30c8\u5316\ndifference_list = []\n# \uff11\u304b\u3089\uff4e\u307e\u3067\u30ea\u30b9\u30c8\u306b\u5165\u308c\u3066\u3001i\u756a\u76ee\u307e\u3067\u3068i\u756a\u76ee\u304b\u3089\u306e\u5408\u8a08\u306e\u5dee\u3092score\u306b\u4ee3\u5165 \nfor i in range(n):\n    score = abs(sum(w[:i])-sum(w[i:]))\n    # score\u306e\u5024\u3092difference_list\u306b\u8ffd\u52a0\n    difference_list.append(score)\n# difference_list\u306e\u6700\u5c0f\u5024\u3092\u51fa\u529b\nprint(min(difference_list))"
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
