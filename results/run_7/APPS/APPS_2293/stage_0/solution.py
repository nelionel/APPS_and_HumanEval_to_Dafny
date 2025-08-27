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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nm, n = list(map(int, input().split()))\nDora = []\nSwiper = []\nall = set([i for i in range(1, n+1)])\nfor _ in range(m):\n    a = set(list(map(int, input().split()))[1:])\n    Dora.append(a)\n    Swiper.append(all.difference(a))\n\nflag = 1\nfor i in range(m):\n    for j in range(m):\n        if Dora[i] | Swiper[j] == Swiper[j]:\n            flag = 0\n            break\n    if flag == 0:\n        break\n\nif flag == 1:\n    print(\"possible\")\nelse:\n    print(\"impossible\")\n"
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
