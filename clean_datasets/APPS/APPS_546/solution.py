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
        _SRC = "g = set(input())\ns = input()\nn = int(input())\na = s.find(\"*\")\nfor _ in range(n):\n    temp = input()\n    if a == -1:\n        if len(temp) != len(s):\n            print(\"NO\")\n        else:\n            for i in range(len(s)):\n                if s[i] == '?':\n                    if temp[i] not in g:\n                        print(\"NO\")\n                        break\n                elif s[i] != temp[i]:\n                    print(\"NO\")\n                    break\n            else:\n                print(\"YES\")\n    else:\n        if len(temp) < len(s)-1:\n            print(\"NO\")\n        else:\n            for i in range(a):\n                if s[i] == '?':\n                    if temp[i] not in g:\n                        print(\"NO\")\n                        break\n                elif s[i] != temp[i]:\n                    print(\"NO\")\n                    break\n            else:\n                for i in range(-(len(s) - a-1), 0):\n                    if s[i] == '?':\n                        if temp[i] not in g:\n                            print(\"NO\")\n                            break\n                    elif s[i] != temp[i]:\n                        print(\"NO\")\n                        break\n                else:\n                    for i in range(a, len(temp)-(len(s) - a-1)):\n                        if temp[i] in g:\n                            print(\"NO\")\n                            break\n                    else:\n                        print(\"YES\")"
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
