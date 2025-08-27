import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 0.50 1\n') == '0.500000000000000\n'
    assert solve('1 0.50 4\n') == '0.937500000000000\n'
    assert solve('4 0.20 2\n') == '0.400000000000000\n'
    assert solve('2000 0.61 2000\n') == '1219.999999999999545\n'
    assert solve('100 1.00 200\n') == '100.000000000000000\n'
    assert solve('417 0.57 742\n') == '414.074442142061741\n'
    assert solve('100 0.01 53\n') == '0.530000000000000\n'
    assert solve('300 0.05 55\n') == '2.750000000000001\n'
    assert solve('1400 0.02 200\n') == '3.999999999999999\n'
    assert solve('2000 0.01 234\n') == '2.340000000000000\n'
    assert solve('1 0.01 2000\n') == '0.999999998136245\n'
    assert solve('300 0.99 1000\n') == '299.999999999999886\n'
    assert solve('400 0.96 1754\n') == '400.000000000000171\n'
    assert solve('2000 0.93 100\n') == '93.000000000000014\n'
    assert solve('1000 0.90 1733\n') == '999.999999999999545\n'
    assert solve('1 1.00 1\n') == '1.000000000000000\n'
    assert solve('2000 1.00 2000\n') == '2000.000000000000000\n'
    assert solve('2000 0.00 2000\n') == '0.000000000000000\n'
    assert solve('2000 0.01 2000\n') == '20.000000000000004\n'
    assert solve('2000 0.99 2000\n') == '1980.000000000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
