import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n') == '1\n'
    assert solve('4 12\n') == '3\n'
    assert solve('999999999999999999 999999999999999986\n') == '1\n'
    assert solve('1000000000000000000 1000000000000000000\n') == '1\n'
    assert solve('1000000000000000000 999999999999999999\n') == '1\n'
    assert solve('999999999999999999 1000000000000000000\n') == '2\n'
    assert solve('1 1000000000000000000\n') == '1000000000000000000\n'
    assert solve('1 1\n') == '1\n'
    assert solve('1000000001 1000000000000000000\n') == '1000000000\n'
    assert solve('4 10\n') == '3\n'
    assert solve('5 13\n') == '3\n'
    assert solve('24 3\n') == '1\n'
    assert solve('4 2\n') == '1\n'
    assert solve('6 10\n') == '2\n'
    assert solve('999 1001\n') == '2\n'
    assert solve('10 25\n') == '3\n'
    assert solve('4 15\n') == '4\n'
    assert solve('3 5\n') == '2\n'
    assert solve('4 6\n') == '2\n'
    assert solve('10 2\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
