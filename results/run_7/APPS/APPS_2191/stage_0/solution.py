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
        _SRC = "n=int(input())\ns=input()\n\nN=n\n\nN0 = 2**(N-1).bit_length()\ndata = [n]*(2*N0)\nINF = n\n# \u533a\u9593[l, r+1)\u306e\u5024\u3092v\u306b\u66f8\u304d\u63db\u3048\u308b\n# v\u306f(t, value)\u3068\u3044\u3046\u5024\u306b\u3059\u308b (\u65b0\u3057\u3044\u5024\u307b\u3069t\u306f\u5927\u304d\u304f\u306a\u308b)\ndef update(l, r, v):\n    L = l + N0; R = r + N0\n    while L < R:\n        if R & 1:\n            R -= 1\n            data[R-1] = min(v,data[R-1])\n\n        if L & 1:\n            data[L-1] = min(v,data[L-1])\n            L += 1\n        L >>= 1; R >>= 1\n# a_i\u306e\u73fe\u5728\u306e\u5024\u3092\u53d6\u5f97\ndef _query(k):\n    k += N0-1\n    s = INF\n    while k >= 0:\n        if data[k]:\n            s = min(s, data[k])\n        k = (k - 1) // 2\n    return s\n# \u3053\u308c\u3092\u547c\u3073\u51fa\u3059\ndef query(k):\n    return _query(k)\n\nalice=[int(s[i]==\"0\") for i in range(n)]\nbob=[int(s[i]==\"1\") for i in range(n)]\nfor i in range(1,n):\n    alice[i]+=alice[i-1]\n    bob[i]+=bob[i-1]\nalice.append(0)\nbob.append(0)\n\nupdate_que=[[] for i in range(n)]\n\nalice_win=[]\nid=0\nwhile id<n:\n    if s[id]!=\"0\":\n        pos=id\n        while pos<n and s[pos]!=\"0\":\n            pos+=1\n        update_que[pos-id-1].append(id)\n        id=pos\n    else:\n        id+=1\nbob_win=[]\nid=0\nwhile id<n:\n    if s[id]!=\"1\":\n        pos=id\n        while pos<n and s[pos]!=\"1\":\n            pos+=1\n        update_que[pos-id-1].append(id)\n        id=pos\n    else:\n        id+=1\n\n\nans=[0]*n\nfor i in range(n-1,-1,-1):\n    for id in update_que[i]:\n        update(0,id+1,id)\n    pos=0\n    res=0\n    while pos<n-i:\n        check1=alice[pos+i]-alice[pos-1]\n        check2=bob[pos+i]-bob[pos-1]\n        if not check1 or not check2:\n            res+=1\n            pos+=i+1\n        else:\n            npos=query(pos)\n            if query(pos)==n:\n                break\n            else:\n                pos=npos+i+1\n                res+=1\n    ans[i]=res\n\nprint(*ans)\n"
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
