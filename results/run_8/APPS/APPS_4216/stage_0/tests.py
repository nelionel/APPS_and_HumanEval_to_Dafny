import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10000\n') == '3\n'
    assert solve('1000003\n') == '7\n'
    assert solve('9876543210\n') == '6\n'
    assert solve('1\n') == '1\n'
    assert solve('6983776800\n') == '5\n'
    assert solve('66819323\n') == '5\n'
    assert solve('158260522\n') == '5\n'
    assert solve('121\n') == '2\n'
    assert solve('10000000000\n') == '6\n'
    assert solve('1881548213\n') == '6\n'
    assert solve('1483485061\n') == '7\n'
    assert solve('3042820177\n') == '8\n'
    assert solve('9162273481\n') == '9\n'
    assert solve('9998200081\n') == '5\n'
    assert solve('9999999967\n') == '10\n'
    print('OK')

if __name__ == '__main__':
    main()
