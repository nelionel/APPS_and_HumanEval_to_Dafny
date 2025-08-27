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
        _SRC = "n=int(input())\ns=input()\nstack=[]\nfor i in s:\n\tif i==\"(\":\n\t\tstack.append(i)\n\telif i==\")\":\n\t\tif len(stack)>0:\n\t\t\tif (stack[-1]==\"(\"):\n\t\t\t\tstack.pop()\n\t\t\telse:\n\t\t\t\tstack.append(\")\")\n\t\telse:\n\t\t\tstack.append(\")\")\nif len(stack)==0:\n\tprint (\"Yes\")\n\treturn\nif len(stack)==2:\n\tif stack[0]==\")\" and stack[1]==\"(\":\n\t\tprint (\"Yes\")\n\t\treturn\n\telse:\n\t\tprint (\"No\")\n\t\treturn\nelse:\n\tprint (\"No\")"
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
