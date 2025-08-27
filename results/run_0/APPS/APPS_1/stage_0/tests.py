import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('100\n') == '99\n'
    assert solve('48\n') == '48\n'
    assert solve('521\n') == '499\n'
    assert solve('1\n') == '1\n'
    assert solve('2\n') == '2\n'
    assert solve('3\n') == '3\n'
    assert solve('39188\n') == '38999\n'
    assert solve('5\n') == '5\n'
    assert solve('6\n') == '6\n'
    assert solve('7\n') == '7\n'
    assert solve('8\n') == '8\n'
    assert solve('9\n') == '9\n'
    assert solve('10\n') == '9\n'
    assert solve('59999154\n') == '59998999\n'
    assert solve('1000\n') == '999\n'
    assert solve('10000\n') == '9999\n'
    assert solve('100000\n') == '99999\n'
    assert solve('1000000\n') == '999999\n'
    assert solve('10000000\n') == '9999999\n'
    assert solve('100000000\n') == '99999999\n'
    print('OK')

if __name__ == '__main__':
    main()
