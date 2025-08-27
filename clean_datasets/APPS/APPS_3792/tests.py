import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 4\naa\nbb\n') == '6\n'
    assert solve('3 3\naba\nbba\n') == '8\n'
    assert solve('4 5\nabbb\nbaaa\n') == '8\n'
    assert solve('1 1\na\na\n') == '1'
    assert solve('1 1000000000\na\na\n') == '1'
    assert solve('10 1\nbbbaaaabbb\nbbbbaaabbb\n') == '10\n'
    assert solve('10 10\naabaaaabba\naabbaaabba\n') == '52\n'
    assert solve('10 100\naabaaaaaab\naabbaaabab\n') == '144\n'
    assert solve('10 1\nbaaabaaaaa\nbaaabaaaab\n') == '10\n'
    assert solve('10 10\nbabbbbbaaa\nbabbbbbaab\n') == '11\n'
    assert solve('10 100\nababaaaaba\nababaaaabb\n') == '11\n'
    assert solve('10 1\naaaaaaaaba\nbaabaaaaba\n') == '10\n'
    assert solve('10 10\naaaaaaaaba\nbaaaaabbaa\n') == '79\n'
    assert solve('10 100\naaaaaaaaab\nbaabbbabaa\n') == '459\n'
    assert solve('10 1\naaaabbabaa\nbaaaaaaaba\n') == '10\n'
    assert solve('10 10\naaaababbbb\nbaaaaaaaaa\n') == '79\n'
    assert solve('10 100\naaabaabaaa\nbaaaaaaaaa\n') == '418\n'
    assert solve('100 1\naaaaaababbbbaaaaababbabbaaababaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaababbbbabbbaabbaaaaaabaabaaaa\naaaaaababbbbaaaaababbabbaaababbaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabaabbbbbaaaaaaaaaabaaaababbbba\n') == '100\n'
    assert solve('100 100\nabaaaaaabababbbbbbaabbbbabaaabaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabaaabababbaaabababbbaabbbaabbb\nabaaaaaabababbbbbbaabbbbabaaabbaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabaabaabbbbbabaaabbbbaabbaabba\n') == '6464\n'
    assert solve('100 10000\nbbaabaabbaaabbaaabbaaabababaabaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabbbaaaabbbbaaabbbabbbbabaaa\nbbaabaabbaaabbaaabbaaabababaabbaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabbbbabaaababaabaaababaaaabbab\n') == '576427\n'
    print('OK')

if __name__ == '__main__':
    main()
