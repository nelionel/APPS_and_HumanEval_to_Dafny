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
        _SRC = "n = (int(input()))\nR = list(map(int,input().split()))\nTime = 0;\ncheck = False\nOutput = []\nwhile (check == False):\n    pos_max = [];     pos_sec = [];    Max_sec = -1;\n    Max_num = 0;    Max = -1;\n    Min = 999999999;     Time += 1;\n    string = ''\n    for i in range(len(R)-1,-1,-1):\n        if (R[i] < Min):\n            Min = R[i]\n        if (R[i] > Max):\n            Max_sec = Max;      Max = R[i];\n            pos_sec = pos_max;   pos_max = [];\n            pos_max.append(i);\n            Max_num = 1\n        elif (R[i] == Max):\n            Max_num += 1;\n            pos_max.append(i)\n        elif (R[i] > Max_sec):\n            Max_sec = R[i]\n            pos_sec = []\n            pos_sec.append(i)\n#    print(Max,' ',Max_sec,' ',pos_max,' ',pos_sec,' ',R)\n    if (Max == Min):\n        check = True\n        break\n    if (Max_num > 1):\n        if (Max_num % 2 == 1):\n            j = 0;  some = []\n            for k in range(n-1,-1,-1):\n                if (pos_max[j] == k):\n                    if (R[k] != 0): R[k] -= 1;\n                    some.append(k)\n                    j += 1;\n                    if (j > 2):  j = 0;\n            j = len(some)-1\n            for k in range(n):\n                if (some[j] == k):\n                    string += '1'\n                    j -= 1\n                    if (j < 0): j = 0;\n                else : string += '0';\n        else :\n            j = 0;      some = [];\n            for k in range(n-1,-1,-1):\n                if (pos_max[j] == k):\n                    if (R[k] != 0): R[k] -= 1;\n                    some.append(k);\n                  #  print('1', end='')\n                    j += 1;\n                    if (j > 1):  j = 1;\n            j = len(some)-1\n            for k in range(n):\n                if (some[j] == k):\n                    string += '1'\n                    j -= 1\n                    if (j < 0): j = 0;\n                else : string += '0';\n    else :\n        for k in range(n):\n         ##   print('k is ',k)\n            if (pos_max[0] == k):\n                if (R[k] != 0): R[k] -= 1;\n                string += '1'\n                #print('1', end='')\n                continue\n            if (pos_sec[0] == k):\n                if (R[k] != 0): R[k] -= 1;\n                string += '1'\n                #print('1', end='')\n                continue\n            string += '0'\n            #print('0', end='');\n     #   print('\\n')\n    Output.append(string)\n\nprint(Max)\nprint(Time-1)\nfor i in range(len(Output)):\n    print(Output[i])"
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
