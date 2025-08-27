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
        _SRC = "t=int(input())\nno_of_chars = 256\n  \n# Function to find smallest window  \n# containing all characters of 'pat'  \ndef findSubString(string, pat):  \n    len1 = len(string)  \n    len2 = len(pat)  \n    if len1 < len2:  \n      \n        return 0\n    hash_pat = [0] * no_of_chars \n    hash_str = [0] * no_of_chars  \n    for i in range(0, len2):  \n        hash_pat[ord(pat[i])] += 1\n  \n    start, start_index, min_len = 0, -1, float('inf')  \n    count = 0 # count of characters  \n    for j in range(0, len1):  \n        hash_str[ord(string[j])] += 1\n        if (hash_pat[ord(string[j])] != 0 and\n            hash_str[ord(string[j])] <= \n            hash_pat[ord(string[j])]):  \n            count += 1\n        if count == len2:  \n            while (hash_str[ord(string[start])] >  \n                   hash_pat[ord(string[start])] or\n                   hash_pat[ord(string[start])] == 0):  \n              \n                if (hash_str[ord(string[start])] >  \n                    hash_pat[ord(string[start])]):  \n                    hash_str[ord(string[start])] -= 1\n                start += 1\n            len_window = j - start + 1\n            if min_len > len_window:  \n              \n                min_len = len_window  \n                start_index = start  \n    if start_index == -1: \n        return 0\n      \n    # Return substring starting from  \n    # start_index and length min_len  \n    return min_len\nwhile t:\n    t-=1\n    a=input()\n    x=\"123\"\n    print(findSubString(a,x))\n    \n"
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
