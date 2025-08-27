import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('bb\n') == '1 2\n'
    assert solve('baab\n') == '2 4\n'
    assert solve('babb\n') == '2 5\n'
    assert solve('babaa\n') == '2 7\n'
    assert solve('baabbbb\n') == '7 11\n'
    assert solve('babbbbbaaabaabbabbabbababbaaba\n') == '102 142\n'
    assert solve('baabaababaabbaabaaabbbaaaaaabbbabaaaabbbaaaaaaaaabbaabbbaabbaabbaabbababbbbbaaabbaabaaaaabaababbbbababaabaababbbaabbbaabbbbaaaabaabbbaabbbbbabbbabbabaaaabbbabbbaabaaaabbbbabbbababbabaaaabbabababbaaaaaabaabaaaaabbbbabbabbababaaaaabbbbaabaaaaabaaabbaaaaabaabbabbabaaabbaaabbaabbaabaabbbabbaabaabbabaabbbabaaaabbbbbbbbbabaaaaaaabaaaaaabaaabbababbabb\n') == '14924 15322\n'
    assert solve('bbabaaabaaaabaabbababbbabababaabaaaaabbaabbbbbaababaabbbaabaabaaaababaabaabbabaaabaabbbabbaaaaaaabaabababaaabaaabbbabbabbaabaaabaabbbbbabbababbbbbbbababbababbbabbbbbababaaaababaabbabaaabbaaabaabbbbabbaaababbbbbbaaabbaaabbaaabaaaaaababaabababaabaaabaaaabaabbabbabbbbabbaaabaabbaababaaabbbbbaabbbbabbbabaabaaabbbbbbbbabbaaabbabbbabaaabbbabaaaabbbbbbaabbbbabbaabaabbabbbbbbaaabbbabbbaaaaaaabbaabaababbabaabaaaaabaaabbaabaaaaabaababaabababbabbababbbabbbaabbbaabababbbbaabababaaaabbabbaabbbaaba\n') == '29662 30369\n'
    assert solve('a\n') == '0 1\n'
    assert solve('aa\n') == '1 2\n'
    assert solve('bb\n') == '1 2\n'
    assert solve('aba\n') == '0 4\n'
    assert solve('ab\n') == '0 2\n'
    assert solve('ba\n') == '0 2\n'
    print('OK')

if __name__ == '__main__':
    main()
