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
        _SRC = "\nn,pos= (int(x) for x in input('').split())\ns = input('')\n\ndef dis(a, b):\n    a=ord(a)\n    b=ord(b)\n    return min(abs(a - b), abs(a+26-b), abs(b+26-a))\n\nd = [dis(s[i], s[len(s)-i-1]) for i in range((len(s) + 1)//2)]\npos -= 1\nif pos >= (len(s) + 1) // 2:\n    pos = len(s) - pos - 1\n#print(pos)\n\n#print(d)\nfor rightmost, v in enumerate(reversed(d)):\n    if v!=0:\n        rightmost = len(d) - rightmost - 1\n        break\nfor leftmost, v in enumerate(d):\n    if v!=0:\n        break\n#print(leftmost, rightmost)\nans = min(abs(rightmost - pos) + rightmost - leftmost, abs(pos - leftmost) + rightmost - leftmost) + sum(d)\nif sum(d) == 0:\n    print(0)\nelse:\n    print(ans)\n\n"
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
