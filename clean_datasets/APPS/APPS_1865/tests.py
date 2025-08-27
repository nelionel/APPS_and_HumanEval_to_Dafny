import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n5 2 5 1 4\n') == '2\n0 3\n4 2\n'
    assert solve('6\n10 20 20 40 60 60\n') == '0\n'
    assert solve('2\n101 100\n') == '1\n0 1\n'
    assert solve('1\n1000\n') == '0\n'
    assert solve('2\n1000000000 -1000000000\n') == '1\n0 1\n'
    assert solve('8\n5 2 6 8 3 1 6 8\n') == '4\n0 5\n4 2\n5 3\n6 5\n'
    assert solve('2\n200000000 199999999\n') == '1\n0 1\n'
    assert solve('3\n100000000 100000002 100000001\n') == '1\n1 2\n'
    assert solve('5\n1000000000 -10000000 0 8888888 7777777\n') == '3\n0 1\n2 1\n4 2\n'
    assert solve('5\n10 30 20 50 40\n') == '2\n1 2\n4 3\n'
    print('OK')

if __name__ == '__main__':
    main()
