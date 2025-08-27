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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nt=int(input())\nfor testcases in range(t):\n    n=int(input())\n\n    LIST=[input().strip() for i in range(n)]\n    SET=set()\n\n    ANS=0\n    CHANGE=set()\n    for i in range(n):\n        if LIST[i] in SET:\n            ANS+=1\n            CHANGE.add(i)\n        else:\n            SET.add(LIST[i])\n\n    ALIST=[]\n\n    for i in range(n):\n        if i in CHANGE:\n            flag=0\n            now=LIST[i]\n            \n            for j in range(4):\n                for k in range(10):\n                    x=now[:j]+str(k)+now[j+1:]\n\n                    if x in SET:\n                        continue\n                    else:\n                        ALIST.append(x)\n                        SET.add(x)\n                        flag=1\n                        break\n                if flag:\n                    break\n\n        else:\n            ALIST.append(LIST[i])\n    print(ANS)\n    print(\"\\n\".join(ALIST))\n\n    \n\n    \n"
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
