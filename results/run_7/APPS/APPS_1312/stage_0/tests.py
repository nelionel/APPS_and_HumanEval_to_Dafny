import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('12 4\n') == '3 3 3 3 '
    assert solve('15 6\n') == '2 2 2 3 3 3 '
    assert solve('18 8\n') == '2 2 2 2 2 2 3 3 '
    assert solve('1 1\n') == '1 '
    assert solve('2 1\n') == '2 '
    assert solve('100 1\n') == '100 '
    assert solve('100 100\n') == '1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 '
    assert solve('100 10\n') == '10 10 10 10 10 10 10 10 10 10 '
    assert solve('64 8\n') == '8 8 8 8 8 8 8 8 '
    assert solve('81 27\n') == '3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 '
    assert solve('100 99\n') == '1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 2 '
    assert solve('100 51\n') == '1 1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 '
    assert solve('100 49\n') == '2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 3 3 '
    assert solve('100 13\n') == '7 7 7 7 8 8 8 8 8 8 8 8 8 '
    assert solve('97 11\n') == '8 8 9 9 9 9 9 9 9 9 9 '
    assert solve('19 3\n') == '6 6 7 '
    assert solve('99 10\n') == '9 10 10 10 10 10 10 10 10 10 '
    assert solve('88 5\n') == '17 17 18 18 18 '
    assert solve('87 34\n') == '2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 '
    assert solve('97 55\n') == '1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 '
    print('OK')

if __name__ == '__main__':
    main()
