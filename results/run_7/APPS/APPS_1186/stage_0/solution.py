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
        _SRC = "def test(x, i):\n\ti = list(i)\n\tok = True\n\tfor j in range(x):\n\t\tif (i[j] == j+1 or (i[j]&(j+1) != 0)):\n\t\t\tok = False\n\tif ok:\n\t\tprint(i)\n\ndef comp(n):\n\treturn 2**len(bin(n)[2:])-1-n\n\nn = int(input())\nnn = n\nif (n%2 == 0):\n\tx = []\n\twhile (n != 0):\n\t\t#add n to comp(n) to the front of x\n\t\tfor i in range(comp(n), n+1):\n\t\t\tx.append(i)\n\t\tn = comp(n)-1\n\n\tx.reverse()\n\tprint(\"YES\")\n\tprint(' '.join([str(i) for i in x]))\nelse:\n\tprint(\"NO\")\n\npow2 = [2**i for i in range(20)]\ndef make(n):\n\tif n <= 5: return []\n\tif n == 6: return [3, 6, 1, 5, 4, 2]\n\tif n == 7: return [3, 6, 1, 5, 4, 7, 2]\n\tif n in pow2:\n\t\treturn []\n\tshift = 2**(len(bin(n)[2:])-1)\n\tarray = [i for i in range(shift, n+1)]\n\tarray = array[1:] + [array[0]]\n\treturn make(shift-1) + array\n\nn = nn\nk = make(n)\nif k == []:\n\tprint(\"NO\")\nelse:\n\tprint(\"YES\")\n\tprint(' '.join([str(i) for i in k]))\n"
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
