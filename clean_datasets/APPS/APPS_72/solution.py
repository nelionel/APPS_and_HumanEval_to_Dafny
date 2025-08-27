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
        _SRC = "turns = int(input())\ns0 = input()\ns1 = input()\ns2 = input()\n\nd0 = dict()\nd1 = dict()\nd2 = dict()\n\nalphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'\nfor char in alphabet:\n\td0[char] = 0\n\td1[char] = 0\n\td2[char] = 0\n\nfor char in s0:\n\td0[char] += 1\nfor char in s1:\n\td1[char] += 1\nfor char in s2:\n\td2[char] += 1\t\n\nm0 = max([d0[char] for char in alphabet])\nm1 = max([d1[char] for char in alphabet])\nm2 = max([d2[char] for char in alphabet])\n\nl0 = len(s0)\nl1 = len(s1)\nl2 = len(s2)\n\nif turns == 1 and m0 == l0:\n\tscore0 = m0 - 1\nelse:\n\tscore0 = min(l0,m0+turns)\n\nif turns == 1 and m1 == l1:\n\tscore1 = m1 - 1\nelse:\n\tscore1 = min(l1,m1+turns)\n\nif turns == 1 and m2 == l2:\n\tscore2 = m2 - 1\nelse:\n\tscore2 = min(l2,m2+turns)\n\t\nscores = [score0,score1,score2]\nbestscore = max(scores)\n\nwinnerlist = [i for i in range(3) if scores[i] == bestscore]\nif len(winnerlist) > 1:\n\tprint('Draw')\nelse:\n\tprint(['Kuro','Shiro','Katie'][winnerlist[0]])"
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
