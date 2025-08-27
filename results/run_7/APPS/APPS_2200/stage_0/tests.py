import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 1 4\n12 6 11 9 1\n') == '0 2 3 1 1 '
    assert solve('3 1 2\n1 2 3\n') == '1 0 1 '
    assert solve('1 1 1\n1\n') == '0 '
    assert solve('1 1 1000000000\n1000000000\n') == '0 '
    assert solve('1 1 1000000000\n999999999\n') == '999999999 '
    assert solve('10 1 100000000\n999999999 999999999 999999999 999999999 999999999 999999999 999999999 999999999 999999999 999999999\n') == '99999999 99999999 99999999 99999999 99999999 99999999 99999999 99999999 99999999 99999999 '
    print('OK')

if __name__ == '__main__':
    main()
