import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 2 4 5 10\n') == '1 1 3 5 9\n'
    assert solve('10\n10000 10 50605065 1 5 89 5 999999999 60506056 1000000000\n') == '9999 9 50605065 1 5 89 5 999999999 60506055 999999999\n'
    assert solve('1\n999999999\n') == '999999999\n'
    assert solve('1\n1000000000\n') == '999999999\n'
    assert solve('1\n210400\n') == '210399\n'
    assert solve('5\n100000000 100000000 100000000 100000000 100000000\n') == '99999999 99999999 99999999 99999999 99999999\n'
    assert solve('1\n2441139\n') == '2441139\n'
    assert solve('2\n2 2\n') == '1 1\n'
    assert solve('3\n2 2 2\n') == '1 1 1\n'
    assert solve('2\n4 4\n') == '3 3\n'
    print('OK')

if __name__ == '__main__':
    main()
