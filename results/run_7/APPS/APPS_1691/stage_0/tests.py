import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2\n') == '2 3 5 8 11 '
    assert solve('10 3\n') == '2 3 4 6 9 12 16 21 26 31 '
    assert solve('17 5\n') == '2 3 4 6 9 12 16 21 26 31 37 44 51 59 68 77 86 '
    assert solve('5 3\n') == '2 3 5 8 11 '
    assert solve('7 5\n') == '2 3 4 6 9 12 15 '
    assert solve('7 4\n') == '2 3 5 8 12 17 22 '
    assert solve('7 3\n') == '2 3 5 8 12 17 22 '
    assert solve('7 2\n') == '2 3 4 6 9 12 15 '
    assert solve('10 7\n') == '2 3 4 6 9 12 16 21 26 31 '
    assert solve('5 3\n') == '2 3 5 8 11 '
    assert solve('7 5\n') == '2 3 4 6 9 12 15 '
    assert solve('20 11\n') == '2 3 5 8 12 17 23 30 38 47 56 66 77 89 102 116 131 147 164 181 '
    assert solve('8 5\n') == '2 3 5 8 11 15 20 25 '
    print('OK')

if __name__ == '__main__':
    main()
