import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 1 2\n') == '12\n'
    assert solve('2 1 5\n') == '6\n'
    assert solve('3 1 1\n') == '5\n'
    assert solve('5 5 5\n') == '60\n'
    assert solve('4 0 0\n') == '0\n'
    assert solve('6 0 6\n') == '30\n'
    assert solve('6 6 0\n') == '30\n'
    assert solve('2 1 2\n') == '3\n'
    assert solve('100000000 1 0\n') == '99999999\n'
    assert solve('2 0 0\n') == '0\n'
    assert solve('2 100000000 100000000\n') == '200000000\n'
    assert solve('2 100000000 0\n') == '100000000\n'
    assert solve('2 0 100000000\n') == '100000000\n'
    assert solve('100000000 0 0\n') == '0\n'
    assert solve('100000000 100000000 100000000\n') == '266578227200000000\n'
    assert solve('100000000 100000000 0\n') == '9999999900000000\n'
    assert solve('100000000 0 100000000\n') == '9999999900000000\n'
    assert solve('2 50000000 0\n') == '50000000\n'
    assert solve('2 50000000 100000000\n') == '150000000\n'
    assert solve('2 50000000 0\n') == '50000000\n'
    print('OK')

if __name__ == '__main__':
    main()
