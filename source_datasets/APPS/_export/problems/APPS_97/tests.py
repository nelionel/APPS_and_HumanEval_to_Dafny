import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3 2 2 -1 1\n') == '0 0'
    assert solve('4 4 2 0 1 1\n') == '-1'
    assert solve('10 10 10 1 -1 0\n') == '-1'
    assert solve('1000000000 1000000000 1 1000000000 0 1\n') == '-1'
    assert solve('2 1 1 0 -1 -1\n') == '0 1'
    assert solve('4 2 1 2 1 1\n') == '-1'
    assert solve('5 3 4 3 1 -1\n') == '0 3'
    assert solve('15 9 1 1 1 1\n') == '15 9'
    assert solve('15 9 1 1 -1 -1\n') == '0 0'
    assert solve('15 9 2 1 1 1\n') == '-1'
    assert solve('15 9 2 1 -1 1\n') == '15 0'
    assert solve('1000000000 999999999 999999998 999999999 -1 -1\n') == '1000000000 999999999'
    assert solve('1000000000 999999999 999999998 999999999 -1 1\n') == '1000000000 999999999'
    assert solve('15 9 3 2 1 1\n') == '-1'
    assert solve('15 9 3 2 1 -1\n') == '-1'
    assert solve('4 4 0 1 0 1\n') == '0 4'
    assert solve('4 4 4 2 0 -1\n') == '4 0'
    assert solve('1000000000 999999999 999999999 999999999 1 1\n') == '1000000000 0'
    assert solve('1000000000 999999999 999999998 999999999 1 1\n') == '0 999999999'
    assert solve('1000000000 999999999 999999998 999999999 1 -1\n') == '0 999999999'
    print('OK')

if __name__ == '__main__':
    main()
