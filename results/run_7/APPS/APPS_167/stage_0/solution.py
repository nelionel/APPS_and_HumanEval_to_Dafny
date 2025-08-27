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
        _SRC = "def get_substr_ends(haystack, needle):\n\tans = [-1]\n\tindex = 0\n\tfor char in needle:\n\t\twhile index < len(haystack) and char != haystack[index]:\n\t\t\tindex += 1\n\t\tans.append(index)\n\t\tif index < len(haystack):\n\t\t\tindex += 1\n\treturn ans\n\nhaystack = input()\nneedle = input()\n\npref = get_substr_ends(haystack, needle)\nsuff = get_substr_ends(haystack[::-1], needle[::-1])\n\npref_index = 0\nsuff_len = 0\nwhile suff_len < len(suff) and suff[suff_len] < len(haystack):\n\tsuff_len += 1\n\nsuff_len -= 1\nbest_str = needle[len(needle) - suff_len:]\n\nif len(best_str) == len(needle):\n\tprint(needle)\n\treturn\n\nfor pref_len in range(1, len(pref)):\n\twhile suff_len >= 0 and suff[suff_len] + pref[pref_len] + 2 > len(haystack):\n\t\tsuff_len -= 1\n\tans = pref_len + suff_len\n\tif ans > len(best_str) and suff_len >= 0:\n\t\tbest_str = needle[:pref_len] + needle[len(needle) - suff_len:]\n\nprint(best_str if best_str else '-')\n"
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
