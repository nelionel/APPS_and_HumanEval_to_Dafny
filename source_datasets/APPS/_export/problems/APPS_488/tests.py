import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('aabb\n') == '2\n'
    assert solve('aabcaa\n') == '1\n'
    assert solve('abbcccbba\n') == '1\n'
    assert solve('aaaaaaaaaaa\n') == '0\n'
    assert solve('aaaaaaaaabbbbbaaaabaaaaaaaaaaaaaaaaabaaaaaabbbbbbbaaabbbbbbbbbbbbbbbbbbbbbaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == '12\n'
    assert solve('abc\n') == '1\n'
    assert solve('a\n') == '0\n'
    assert solve('ab\n') == '1\n'
    assert solve('ba\n') == '1\n'
    assert solve('aaabbb\n') == '3\n'
    assert solve('abababababab\n') == '1\n'
    assert solve('aaabbbbbbaaa\n') == '3\n'
    assert solve('bbbbbbbbbbbbbbbbbbbbbbddddddddddddddddaaaaaaaaaaaaaccccccccbbbbbbbaaaaaaaaaabbbbbbbbaaaaaaaaaacccccc\n') == '11\n'
    assert solve('bbeeeeaaaaccccbbbbeeeeeeeeeeaaaaddddddddddddddddddbbbbbbbdddeeeeeeeeeeaaaaaaaaeeeeeaaaaadbbbbbbbeadd\n') == '8\n'
    assert solve('abaabaaaabaabbaabaabaabbaabbaabaaaabbaabbaabaabaabaabbabaabbababbababbabaababbaaabbbbaabbabbaabbaaba\n') == '3\n'
    assert solve('bbbbbbbbbbbbbbbbbbbbbbbbbbddddddddddddddddddddddddddddddddddddddcccccccccccccccccccccccccccccccccccc\n') == '26\n'
    assert solve('bcddbbdaebbaeaceaaebaacacbeecdbaeccaccbddedaceeeeecccabcabcbddbadaebcecdeaddcccacaeacddadbbeabeecadc\n') == '3\n'
    assert solve('aaaaaaacccccccccdddddaaaaaaaaccaaaaaaaaaaaccccccccceebbbbbbbbbdddddddddcccccccbbbbbbbbbeeeedddddeeee\n') == '5\n'
    assert solve('cccbcccabcaaaacabcacacccabbacccaccabbbcaaccaaabcccaabcbbcbcabccbccbbacbacabccabcbbbaaaccaaaaccaaccaa\n') == '4\n'
    assert solve('bbbbbbcccccccccccccccccccbbbbaaaaaaaaaccccccbbbbaaaaaaaaaaabbbbbaccccccccccccccccccccbbbbaaaaaabbbbb\n') == '7\n'
    print('OK')

if __name__ == '__main__':
    main()
