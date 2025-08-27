import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('9 7 3 8\n') == '15\n'
    assert solve('2 7 3 7\n') == '14\n'
    assert solve('30 6 17 19\n') == '0\n'
    assert solve('500000000001 1000000000000 100 100\n') == '49999999999900\n'
    assert solve('1000000000000 750000000001 10 100\n') == '5000000000020\n'
    assert solve('1000000000000 750000000001 100 10\n') == '2499999999990\n'
    assert solve('42 1 1 1\n') == '0\n'
    assert solve('1 1000000000000 1 100\n') == '100\n'
    assert solve('7 2 3 7\n') == '3\n'
    assert solve('999999999 2 1 1\n') == '1\n'
    assert solve('999999999999 10000000007 100 100\n') == '70100\n'
    assert solve('10000000001 2 1 1\n') == '1\n'
    assert solve('29 6 1 2\n') == '1\n'
    assert solve('99999999999 6 100 100\n') == '300\n'
    assert solve('1000000000000 7 3 8\n') == '8\n'
    assert solve('99999999999 2 1 1\n') == '1\n'
    assert solve('1 2 1 1\n') == '1\n'
    assert solve('999999999999 2 1 1\n') == '1\n'
    assert solve('9 2 1 1\n') == '1\n'
    assert solve('17 4 5 5\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
