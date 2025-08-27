import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2 6 3\n') == '2\n'
    assert solve('3 1 5 6\n') == '8\n'
    assert solve('8 3 3 2\n') == '2\n'
    assert solve('2 3 10 4\n') == '3\n'
    assert solve('1000000000 1000000000 1000000000 1000000000\n') == '2000000000\n'
    assert solve('500000000 250000000 750000000 1000000000\n') == '1500000000\n'
    assert solve('1 3 2 5\n') == '8\n'
    assert solve('2 3 1 6\n') == '10\n'
    assert solve('9 6 2 5\n') == '3\n'
    assert solve('1 1 1 1\n') == '2\n'
    assert solve('1 1 500 10\n') == '10\n'
    assert solve('500 1 500 1000\n') == '1501\n'
    assert solve('1 2 1 1\n') == '1\n'
    assert solve('89 983 751 1000\n') == '1106\n'
    assert solve('716270982 22102638 553198855 1000000000\n') == '1305831656\n'
    assert solve('1000000000 1 1000000000 999999999\n') == '999999999\n'
    assert solve('999999999 1 1 1000000000\n') == '1000000002\n'
    assert solve('1 2 3 4\n') == '6\n'
    assert solve('1 3 4 5\n') == '7\n'
    assert solve('1 3 2 6\n') == '10\n'
    print('OK')

if __name__ == '__main__':
    main()
