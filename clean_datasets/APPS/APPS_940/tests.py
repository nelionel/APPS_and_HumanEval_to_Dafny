import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4 5\n') == '0\n'
    assert solve('2 5 3\n') == '1\n'
    assert solve('100 10 10\n') == '81\n'
    assert solve('1 1 1\n') == '0\n'
    assert solve('100 100 100\n') == '0\n'
    assert solve('100 1 1\n') == '99\n'
    assert solve('12 34 56\n') == '11\n'
    assert solve('68 1 67\n') == '1\n'
    assert solve('100 100 1\n') == '0\n'
    assert solve('100 1 99\n') == '1\n'
    assert solve('23 56 33\n') == '1\n'
    assert solve('98 12 23\n') == '64\n'
    assert solve('88 2 6\n') == '81\n'
    assert solve('1 50 87\n') == '37\n'
    assert solve('1 50 100\n') == '50\n'
    assert solve('1 92 13\n') == '79\n'
    assert solve('56 42 87\n') == '0\n'
    assert solve('100 100 99\n') == '0\n'
    assert solve('3 1 1\n') == '2\n'
    assert solve('14 21 76\n') == '42\n'
    print('OK')

if __name__ == '__main__':
    main()
