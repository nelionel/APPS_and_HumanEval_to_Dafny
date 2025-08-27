import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2 1\n') == '1\n'
    assert solve('1 0 0\n') == '0\n'
    assert solve('1 1 1\n') == '0\n'
    assert solve('1000000000000000000 0 1000000000000000000\n') == '999999999999999999\n'
    assert solve('1000 0 0\n') == '1998\n'
    assert solve('0 1 0\n') == '0\n'
    assert solve('0 0 1\n') == '0\n'
    assert solve('1 1 0\n') == '0\n'
    assert solve('0 1 1\n') == '0\n'
    assert solve('1000000000000000000 999999999999999999 999999999999999999\n') == '0\n'
    assert solve('1000000000000000000 1000000000000000000 999999999999999999\n') == '0\n'
    assert solve('1000000000000000000 1000000000000000000 1000000000000000000\n') == '0\n'
    assert solve('999999999999999999 999999999999999999 999999999999999999\n') == '0\n'
    assert solve('999999999999999999 1000000000000000000 999999999999999999\n') == '0\n'
    assert solve('999999999999999999 1000000000000000000 1000000000000000000\n') == '0\n'
    assert solve('999999999999999999 999999999999999998 999999999999999999\n') == '0\n'
    assert solve('999999999999999999 999999999999999999 1000000000000000000\n') == '0\n'
    assert solve('10 10 10\n') == '0\n'
    assert solve('9 11 11\n') == '1\n'
    assert solve('10 8 9\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
