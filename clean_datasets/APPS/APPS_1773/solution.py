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
        _SRC = "n=int(input())\npos=[]\nneg=[]\nfor _ in range(n):\n    x,a=list(map(int,input().split()))\n    if x > 0:\n        pos.append((x, a))\n    else:\n        neg.append((-x, a))\npos=[a for x,a in sorted(pos)]\nneg=[a for x,a in sorted(neg)]\nif len(pos)==len(neg):\n    print(sum(pos)+sum(neg))\nelse:\n    if len(pos)<len(neg):\n        pos,neg=neg,pos\n    print(sum(neg)+sum(pos[:len(neg)+1]))\n"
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
