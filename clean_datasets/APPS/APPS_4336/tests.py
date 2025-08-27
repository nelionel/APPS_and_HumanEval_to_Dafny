import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3 1 2\n') == '3.000000 0\n'
    assert solve('2 2 1 1\n') == '2.000000 1\n'
    assert solve('1000000000 1000000000 117928222 908877261\n') == '500000000000000000.000000 0\n'
    assert solve('1000000000 1000000000 500000000 500000000\n') == '500000000000000000.000000 1\n'
    assert solve('1000000000 1000000000 500000000 499999999\n') == '500000000000000000.000000 0\n'
    assert solve('1000000000 1000000000 0 500000000\n') == '500000000000000000.000000 0\n'
    assert solve('1 1 0 0\n') == '0.500000 0\n'
    assert solve('192 78 96 39\n') == '7488.000000 1\n'
    assert solve('1010 23 505 11\n') == '11615.000000 0\n'
    assert solve('1 1000000000 1 1000000000\n') == '500000000.000000 0\n'
    assert solve('80 40 40 20\n') == '1600.000000 1\n'
    print('OK')

if __name__ == '__main__':
    main()
