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
        _SRC = "\nalp = \"abcdefghijklmnopqrstuvwxyz\"\n\ndic = {}\nfor i,s in enumerate(alp):\n    dic[s] = i\n\nlis = [0] * 27\n\nn = int(input())\nS = input()\nans = []\n\nfor i,s in enumerate(S):\n\n    ind = dic[s]\n\n    ans.append(max(lis[ind+1:]) + 1)\n\n    lis[ind] = ans[-1]\n\nprint(max(ans))\nprint(\" \".join(map(str,ans)))\n"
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
