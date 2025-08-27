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
        _SRC = "# cook your dish here\n\nimport operator\n\nno_seq = int(input().strip())\nseqs = []\nfor idx in range(no_seq):\n    input_now = input().strip().split(\" \")\n    seqs.append([int(input_now[0]), int(input_now[1])])\n\nseqs.sort(key=operator.itemgetter(0))\ncurr = seqs[0]\nanswer = 1\nfor i in range(1, no_seq):\n    if curr[1] < seqs[i][0]:\n        answer += 1\n        curr = seqs[i]\n    else:\n        curr[0] = seqs[i][0]\n        curr[1] = min(curr[1], seqs[i][1])\n\nprint(answer)\n"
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
