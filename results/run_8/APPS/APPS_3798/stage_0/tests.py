import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('87654\n30\n') == '10\n'
    assert solve('87654\n138\n') == '100\n'
    assert solve('87654\n45678\n') == '-1\n'
    assert solve('31415926535\n1\n') == '31415926535\n'
    assert solve('1\n31415926535\n') == '-1\n'
    assert solve('100000000000\n1\n') == '10\n'
    assert solve('100000000000\n100000000000\n') == '100000000001\n'
    assert solve('100000000000\n2\n') == '50000000000\n'
    assert solve('100000000000\n3\n') == '99999999998\n'
    assert solve('100000000000\n50000000000\n') == '50000000001\n'
    assert solve('100000000000\n50000000001\n') == '-1\n'
    assert solve('100000000000\n99999999999\n') == '-1\n'
    assert solve('16983563041\n1\n') == '19\n'
    assert solve('1\n1\n') == '2\n'
    assert solve('1\n2\n') == '-1\n'
    assert solve('239484768\n194586924\n') == '-1\n'
    assert solve('2\n1\n') == '2\n'
    assert solve('2\n2\n') == '3\n'
    assert solve('49234683534\n2461734011\n') == '46772949524\n'
    assert solve('4\n1\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
