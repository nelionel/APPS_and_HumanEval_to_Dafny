import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 5 4 0 4\n') == '3\n'
    assert solve('4 5 9 2 1\n') == '-1\n'
    assert solve('0 0 0 0 0\n') == '-1\n'
    assert solve('1 2 1 2 3\n') == '-1\n'
    assert solve('100 0 0 0 0\n') == '20\n'
    assert solve('2 3 4 5 6\n') == '4\n'
    assert solve('1 1 1 1 1\n') == '1\n'
    assert solve('0 1 2 3 4\n') == '2\n'
    assert solve('100 100 100 100 100\n') == '100\n'
    assert solve('93 100 99 90 98\n') == '96\n'
    assert solve('99 99 99 99 99\n') == '99\n'
    assert solve('99 98 98 99 100\n') == '-1\n'
    assert solve('43 83 1 0 23\n') == '30\n'
    assert solve('43 83 1 100 23\n') == '50\n'
    assert solve('57 83 11 4 93\n') == '-1\n'
    assert solve('87 38 19 33 100\n') == '-1\n'
    assert solve('56 0 0 0 4\n') == '12\n'
    assert solve('0 0 0 0 1\n') == '-1\n'
    assert solve('99 100 100 100 100\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
