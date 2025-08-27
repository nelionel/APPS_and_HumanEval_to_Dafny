import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('12 5\n') == '0 1\n'
    assert solve('31 12\n') == '7 12\n'
    assert solve('1000000000000000000 7\n') == '8 7\n'
    assert solve('31960284556200 8515664064180\n') == '14928956427840 8515664064180\n'
    assert solve('1000000000000000000 1000000000000000000\n') == '1000000000000000000 1000000000000000000\n'
    assert solve('1 1000\n') == '1 0\n'
    assert solve('1 1000000\n') == '1 0\n'
    assert solve('1 1000000000000000\n') == '1 0\n'
    assert solve('1 99999999999999999\n') == '1 1\n'
    assert solve('1 4\n') == '1 0\n'
    assert solve('1000000000000001 500000000000000\n') == '1 0\n'
    assert solve('1 1000000000000000000\n') == '1 0\n'
    assert solve('2 4\n') == '2 0\n'
    assert solve('2 1\n') == '0 1\n'
    assert solve('6 19\n') == '6 7\n'
    assert solve('22 5\n') == '0 1\n'
    assert solve('10000000000000000 100000000000000001\n') == '0 1\n'
    assert solve('1 1000000000000\n') == '1 0\n'
    assert solve('2 1000000000000000\n') == '2 0\n'
    assert solve('2 10\n') == '2 2\n'
    print('OK')

if __name__ == '__main__':
    main()
