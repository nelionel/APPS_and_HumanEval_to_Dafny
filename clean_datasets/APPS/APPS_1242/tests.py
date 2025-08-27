import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('bbab\n') == '0 1 1 0\n'
    assert solve('aaaaa\n') == '1 0 0 0 1\n'
    assert solve('abbaabba\n') == '0 0 1 0 1 0 1 1\n'
    assert solve('a\n') == '0\n'
    assert solve('bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb\n') == '0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n'
    assert solve('ababababab\n') == '0 1 1 1 1 1 1 1 1 0\n'
    assert solve('bbb\n') == '0 0 0\n'
    assert solve('b\n') == '0\n'
    assert solve('ab\n') == '0 0\n'
    assert solve('ba\n') == '1 1\n'
    assert solve('ababbaabab\n') == '0 1 1 0 1 0 1 1 1 0\n'
    assert solve('babbbbabbbbbbabababa\n') == '1 1 0 0 0 1 1 0 0 0 0 0 1 1 1 1 1 1 1 1\n'
    assert solve('ababbbaaababbbaaaabb\n') == '0 1 1 0 0 1 0 0 1 1 1 0 0 1 0 0 0 1 0 0\n'
    assert solve('aaaabaaaabaaaabaaaab\n') == '1 0 0 1 1 0 0 0 1 1 0 0 0 1 1 0 0 0 1 0\n'
    assert solve('aaaaabaabaababbababbababbbaaaabbbabbbabbababababab\n') == '1 0 0 0 1 1 0 1 1 0 1 1 1 0 1 1 1 1 0 1 1 1 1 0 0 1 0 0 0 1 0 0 1 1 0 0 1 1 0 1 1 1 1 1 1 1 1 1 1 0\n'
    assert solve('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == '1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1\n'
    assert solve('abaaba\n') == '0 1 0 1 1 1\n'
    assert solve('abaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaabaab\n') == '0 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 1 0 1 0\n'
    assert solve('abababababababababababa\n') == '0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n'
    assert solve('babbaababbaababbaababbaababbaababbaababbaababbaababbaababbaababbaababbaababbaababbaababbaababbaababbaababbaababbaababbaabab\n') == '1 1 0 1 0 1 1 1 0 1 0 1 1 1 0 1 0 1 1 1 0 1 0 1 1 1 0 1 0 1 1 1 0 1 0 1 1 1 0 1 0 1 1 1 0 1 0 1 1 1 0 1 0 1 1 1 0 1 0 1 1 1 0 1 0 1 1 1 0 1 0 1 1 1 0 1 0 1 1 1 0 1 0 1 1 1 0 1 0 1 1 1 0 1 0 1 1 1 0 1 0 1 1 1 0 1 0 1 1 1 0 1 0 1 1 1 0 1 0 1 1 1 0\n'
    print('OK')

if __name__ == '__main__':
    main()
