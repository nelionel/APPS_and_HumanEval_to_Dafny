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
        _SRC = "def main():\n    import sys\n    input = sys.stdin.readline\n\n    # \u5076\u6570\u9577\u542b\u3081\u305f\u56de\u6587\u306e\u9577\u3055\u3092\u6c42\u3081\u308b\n    # R[2*i] = L: S[i]\u3092\u4e2d\u5fc3\u3068\u3059\u308b\u5947\u6570\u9577\u306e\u6700\u5927\u56de\u6587\n    # R[2*i+1] = L: S[i:i+2]\u3092\u4e2d\u5fc3\u3068\u3059\u308b\u5076\u6570\u9577\u306e\u6700\u5927\u56de\u6587\n    # \u30c0\u30df\u30fc\u6587\u5b57\u3092\u631f\u3080\u304c\u3001\u5404 R[i] \u306f\u5b9f\u969b\u306e\u56de\u6587\u306e\u6587\u5b57\u5217\u9577\u3068\u4e00\u81f4\u3059\u308b\n    def manacher(S):\n        C = []\n        for a in S:\n            C.append(a)\n            C.append(0)\n        C.pop()\n\n        L = len(C)\n\n        R = [0] * L\n\n        i = j = 0\n        while i < L:\n            while j <= i < L - j and C[i - j] == C[i + j]:\n                j += 1\n            R[i] = j\n            k = 1\n            while j - R[i - k] > k <= i < L - k:\n                R[i + k] = R[i - k]\n                k += 1\n            i += k\n            j -= k\n        return R\n\n    for _ in range(int(input())):\n        S = input().rstrip('\\n')\n        N = len(S)\n        if N == 1:\n            print(S)\n            continue\n        ii = -1\n        for i in range(N//2):\n            if S[i] != S[N-1-i]:\n                break\n            ii = i\n        if ii >= 0:\n            ss = S[:ii+1]\n            S = S[ii+1:N-ii-1]\n        else:\n            ss = ''\n        N = len(S)\n        if N == 0:\n            print(''.join([ss, ss[::-1]]))\n            continue\n        R = manacher(S)\n        M = 0\n        iii = 0\n        for i in range(N):\n            if R[i*2] > M:\n                if R[i*2]%2 == 0:\n                    continue\n                k = R[i*2] // 2\n                if i-k == 0 or i+k == N-1:\n                    M = R[i*2]\n                    iii = i\n        for i in range(N-1):\n            if R[i*2+1] > M:\n                if R[i*2+1]%2 == 1:\n                    continue\n                k = R[i*2+1] // 2\n                if i-k+1 == 0 or i+k == N-1:\n                    M = R[i*2+1]\n                    iii = i\n        if M & 1:\n            ans = S[iii - M//2: iii + M // 2 + 1]\n        else:\n            ans = S[iii - M // 2 + 1: iii + M // 2 + 1]\n        print(''.join([ss, ans, ss[::-1]]))\n        #print(S, R, iii, M)\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
