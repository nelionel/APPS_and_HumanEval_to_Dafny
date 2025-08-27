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
        _SRC = "\nimport sys\n#sys.stdin=open(\"data.txt\")\ninput=sys.stdin.readline\n\npossible=[0]*26\n\nfor i in input().strip():\n    possible[ord(i)-97]+=1\n\n# make changes\ntemp=[]\nfor i in range(26):\n    if possible[i]%2: temp.append(i)\nwhile len(temp)>1:\n    possible[temp[0]]+=1\n    possible[temp[-1]]-=1\n    temp.pop(0)\n    temp.pop(-1)\n\n# print stuff\nfor i in range(26):\n    print(chr(97+i)*(possible[i]//2),end=\"\")\nif temp: print(chr(97+temp[0]),end=\"\")\nfor i in range(26)[::-1]:\n    print(chr(97+i)*(possible[i]//2),end=\"\")"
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
