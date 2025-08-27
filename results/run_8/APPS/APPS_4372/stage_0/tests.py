import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n3 12 6\n') == '5 3\n'
    assert solve('2\n2 9\n') == '1 7\n'
    assert solve('7\n2 1000000000 4 6 8 4 2\n') == '2999999987 2\n'
    assert solve('6\n13 52 0 13 26 52\n') == '12 13\n'
    assert solve('3\n1000000000 1 1000000000\n') == '1 999999999\n'
    assert solve('10\n1 1000000000 1 1 1 1 1 1 1 1\n') == '9 999999999\n'
    assert solve('10\n1000000000 1 2 3 4 5 6 7 8 9\n') == '8999999955 1\n'
    assert solve('10\n100000000 200000000 300000000 20 500000000 600000000 700000000 800000000 900000000 1000000000\n') == '244999999 20\n'
    assert solve('5\n0 0 1 0 0\n') == '4 1\n'
    print('OK')

if __name__ == '__main__':
    main()
