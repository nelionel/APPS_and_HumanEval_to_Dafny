import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('abacaba\n') == '2\n'
    assert solve('zzzzz\n') == '1\n'
    assert solve('abcde\n') == '3\n'
    assert solve('bcaccacaaabaacaabaaabcbbcbcaacacbcbaaaacccacbbcbaabcbacaacbabacacacaccbbccbcbacbbbbccccabcabaaab\n') == '8\n'
    assert solve('daabcdabbabbacacbaacabacbcaabaacac\n') == '4\n'
    assert solve('abghim\n') == '4\n'
    assert solve('gfliflgfhhdkceacdljgkegmdlhcgkcmlelmbbbmdddgdeeljjhgbbffmemmmkhebgkhadkdajabcjkcgbkgbaeacdedlkklfech\n') == '17\n'
    assert solve('a\n') == '1\n'
    assert solve('aaabbb\n') == '4\n'
    assert solve('ab\n') == '2\n'
    assert solve('abbb\n') == '2\n'
    assert solve('ob\n') == '2\n'
    assert solve('abccba\n') == '3\n'
    assert solve('saaaaaaaas\n') == '2\n'
    assert solve('axxx\n') == '2\n'
    assert solve('abcba\n') == '2\n'
    assert solve('abb\n') == '2\n'
    assert solve('abcdea\n') == '4\n'
    assert solve('axcbb\n') == '3\n'
    assert solve('tmivvdcbbfrfogjviirrximhttoskopwrcmkcborcxvr\n') == '13\n'
    print('OK')

if __name__ == '__main__':
    main()
