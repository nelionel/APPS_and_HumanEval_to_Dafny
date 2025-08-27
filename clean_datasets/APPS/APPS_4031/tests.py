import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\na\naba\nabacaba\nba\naba\n') == 'YES\na\nba\naba\naba\nabacaba\n'
    assert solve('5\na\nabacaba\nba\naba\nabab\n') == 'NO\n'
    assert solve('3\nqwerty\nqwerty\nqwerty\n') == 'YES\nqwerty\nqwerty\nqwerty\n'
    assert solve('1\nwronganswer\n') == 'YES\nwronganswer\n'
    assert solve('3\na\nb\nab\n') == 'NO\n'
    assert solve('2\nababaab\nabaab\n') == 'YES\nabaab\nababaab\n'
    assert solve('2\nq\nqq\n') == 'YES\nq\nqq\n'
    assert solve('5\nabab\nbab\nba\nab\na\n') == 'NO\n'
    assert solve('3\nb\nc\nd\n') == 'NO\n'
    assert solve('3\naba\nbab\nababa\n') == 'NO\n'
    assert solve('4\na\nba\nabacabac\nb\n') == 'NO\n'
    assert solve('4\nab\nba\nabab\na\n') == 'NO\n'
    assert solve('3\naaa\naab\naaab\n') == 'NO\n'
    assert solve('2\nac\nabac\n') == 'YES\nac\nabac\n'
    assert solve('2\na\nb\n') == 'NO\n'
    assert solve('3\nbaa\nbaaaaaaaab\naaaaaa\n') == 'NO\n'
    assert solve('3\naaab\naab\naaaab\n') == 'YES\naab\naaab\naaaab\n'
    assert solve('2\naaba\naba\n') == 'YES\naba\naaba\n'
    assert solve('10\na\nb\nc\nd\nab\nbc\ncd\nabc\nbcd\nabcd\n') == 'NO\n'
    assert solve('5\na\nab\nae\nabcd\nabcde\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
