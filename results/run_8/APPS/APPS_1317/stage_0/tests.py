import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n') == '1\n'
    assert solve('6 5\n') == '13\n'
    assert solve('1000000000 1\n') == '1000000000000000000\n'
    assert solve('1 1\n') == '1\n'
    assert solve('1000000000 81\n') == '12345678987654321\n'
    assert solve('10000 1\n') == '100000000\n'
    assert solve('10000 2\n') == '50000000\n'
    assert solve('10000 3\n') == '11108889\n'
    assert solve('15 1000\n') == '0\n'
    assert solve('10 200\n') == '1\n'
    assert solve('1000000000 1000\n') == '3400000000000000\n'
    assert solve('999999998 229\n') == '8714555372170630\n'
    assert solve('999999999 228\n') == '76946738381041\n'
    assert solve('1 2\n') == '1\n'
    assert solve('10000 5\n') == '36000000\n'
    assert solve('1 10\n') == '0\n'
    assert solve('100 100\n') == '260\n'
    assert solve('360 900\n') == '374\n'
    assert solve('1000 999\n') == '657\n'
    assert solve('12345 1\n') == '152399025\n'
    print('OK')

if __name__ == '__main__':
    main()
