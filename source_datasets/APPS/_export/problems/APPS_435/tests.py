import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\nabba\n') == '4\n'
    assert solve('8 1\naabaabaa\n') == '5\n'
    assert solve('1 0\na\n') == '1\n'
    assert solve('1 1\nb\n') == '1\n'
    assert solve('1 0\nb\n') == '1\n'
    assert solve('1 1\na\n') == '1\n'
    assert solve('10 10\nbbbbbbbbbb\n') == '10\n'
    assert solve('10 2\nbbbbbbbbbb\n') == '10\n'
    assert solve('10 1\nbbabbabbba\n') == '6\n'
    assert solve('10 10\nbbabbbaabb\n') == '10\n'
    assert solve('10 9\nbabababbba\n') == '10\n'
    assert solve('10 4\nbababbaaab\n') == '9\n'
    assert solve('10 10\naabaaabaaa\n') == '10\n'
    assert solve('10 10\naaaabbbaaa\n') == '10\n'
    assert solve('10 1\nbaaaaaaaab\n') == '9\n'
    assert solve('10 5\naaaaabaaaa\n') == '10\n'
    assert solve('10 4\naaaaaaaaaa\n') == '10\n'
    assert solve('100 10\nbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb\n') == '100\n'
    assert solve('100 7\nbbbbabbbbbaabbbabbbbbbbbbbbabbbbbbbbbbbbbbbbbbbbbbbbbabbbbbbbbbbbabbabbbbbbbbbbbbbbbbbbbbbbbbbbbbbab\n') == '93\n'
    assert solve('100 30\nbbaabaaabbbbbbbbbbaababababbbbbbaabaabbbbbbbbabbbbbabbbbabbbbbbbbaabbbbbbbbbabbbbbabbbbbbbbbaaaaabba\n') == '100\n'
    print('OK')

if __name__ == '__main__':
    main()
