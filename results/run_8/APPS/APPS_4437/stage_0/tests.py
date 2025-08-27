import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\nbbbb\n') == '2\nabab\n'
    assert solve('6\nababab\n') == '0\nababab\n'
    assert solve('2\naa\n') == '1\nba\n'
    assert solve('6\nbbbbba\n') == '2\nababba\n'
    assert solve('8\nbbbabbba\n') == '2\nabbaabba\n'
    assert solve('8\nbbabbbaa\n') == '3\nabababba\n'
    print('OK')

if __name__ == '__main__':
    main()
