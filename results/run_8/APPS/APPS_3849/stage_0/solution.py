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
        _SRC = "import sys\nimport copy\ninput = sys.stdin.readline\n\nn,k=list(map(int,input().split()))\nC=list(input().strip())\n\ndef JUDGE(C):\n    ANS_one=0\n    ANS_zero=0\n\n    for c in C:\n        if c==\"0\":\n            ANS_zero+=1\n        else:\n            break\n\n    for c in C[::-1]:\n        if c==\"0\":\n            ANS_zero+=1\n        else:\n            break\n\n    for c in C:\n        if c==\"1\":\n            ANS_one+=1\n        else:\n            break\n\n    for c in C[::-1]:\n        if c==\"1\":\n            ANS_one+=1\n        else:\n            break\n\n    if ANS_zero>=n-k or ANS_one>=n-k:\n        return 1\n    else:\n        return 0\n\nif JUDGE(C)==1:\n    print(\"tokitsukaze\")\n    return\n\nif k>=n-1:\n    print(\"quailty\")\n    return\nif k<n/2:\n    print(\"once again\")\n    return\n    \n\nCAN1=copy.copy(C)\nCAN2=copy.copy(C)\n\nif C[0]==\"0\":\n    for i in range(1,k+1):\n        CAN1[i]=\"1\"\nelse:\n    for i in range(1,k+1):\n        CAN1[i]=\"0\"\n\nif C[-1]==\"0\":\n    for i in range(n-1,n-k-1,-1):\n        CAN2[i]=\"1\"\nelse:\n    for i in range(n-2,n-k-2,-1):\n        CAN2[i]=\"0\"\n\nif JUDGE(CAN1)==1 and JUDGE(CAN2)==1:\n    print(\"quailty\")\n    return\nelse:\n    print(\"once again\")\n    return\n    \n    \n    \n"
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
