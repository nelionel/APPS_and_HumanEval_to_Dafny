import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 6 5 4\n') == '1 2 3\n'
    assert solve('40 40 40 60\n') == '20 20 20\n'
    assert solve('201 101 101 200\n') == '1 100 100\n'
    assert solve('1000000000 666666667 666666667 666666666\n') == '333333333 333333333 333333334\n'
    assert solve('600000000 900000000 500000000 1000000000\n') == '100000000 400000000 500000000\n'
    assert solve('2 2 3 2\n') == '1 1 1\n'
    assert solve('10101000 101000 10001000 10100000\n') == '1000 100000 10000000\n'
    assert solve('3 999999990 999999991 999999992\n') == '1 2 999999989\n'
    assert solve('500000000 500000001 999999999 1000000000\n') == '1 499999999 500000000\n'
    print('OK')

if __name__ == '__main__':
    main()
