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
        _SRC = "# \u5272\u308a\u5207\u308b\u6570\u306f\u3001A\u306e\u7dcf\u548c\u306e\u7d04\u6570\u3067\u3042\u308b\n# \u81ea\u5206\u81ea\u8eab\u3092\u9664\u304f\u7d04\u6570\u306b\u3064\u3044\u3066\u5927\u304d\u3044\u9806\u306b\u3059\u3079\u3066\u8a66\u3057\u3066\u3001\u5f53\u3066\u306f\u307e\u308b\u3082\u306e\u304c\u3042\u308c\u3070\u7b54\u3048\n\n# 8,20\u30927\u306e\u500d\u6570\u306b\u8fd1\u3065\u3051\u308b\u3068\u304d\u3001\n# 8 -> mod 7\u304c1\u3067\u3042\u308a\u3001-1\u304b+6\u30677\u306e\u500d\u6570\u306b\u306a\u308b\n# 20 -> mod 7\u304c6\u3067\u3042\u308a\u3001-6\u304b+1\u30677\u306e\u500d\u6570\u306b\u306a\u308b\n# -1\u3068+1\u3092\u30da\u30a2\u306b\u3059\u308b\u3053\u3068\u304c\u51fa\u6765\u3066\u3001\u3053\u306e\u64cd\u4f5c\u56de\u65701\u3092K = 3\u304b\u3089\u5f15\u304f\u30682\u3068\u306a\u308a\u3001\u3053\u308c\u304c\u5076\u6570\u306a\u3089OK\n\nimport sys\nreadline = sys.stdin.readline\n\nN,K = map(int,readline().split())\nA = list(map(int,readline().split()))\n\nall = sum(A)\ndivisors = []\nfor i in range(1,int(all ** 0.5) + 1):\n  if all % i == 0:\n    divisors.append(i)\n    divisors.append(all // i)\n\ndivisors = sorted(divisors,reverse = True)\n\n#print(divisors)\n\nfor d in divisors:\n  mods = [0] * (N)\n  for i in range(len(A)):\n    mods[i] = A[i] % d\n  mods = sorted(mods)\n  #print(\"d\",d,\"mods\",mods)\n  mods_front = [0] * N\n  mods_front[0] = mods[0]\n  for i in range(1,N):\n    mods_front[i] = mods_front[i - 1] + mods[i]\n  mods_back = [0] * N\n  mods_back[-1] = d - mods[-1]\n  #print(\"mods_front\",mods_front)\n  for i in range(N - 2,-1,-1):\n    mods_back[i] = mods_back[i + 1] + (d - mods[i])\n  #print(\"mods_back\",mods_back)\n  for i in range(N - 1):\n    if mods_front[i] == mods_back[i + 1]:\n      if K >= min(mods_front[i],mods_back[i + 1]):\n        print(d)\n        return\nelse:\n  print(1)"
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
