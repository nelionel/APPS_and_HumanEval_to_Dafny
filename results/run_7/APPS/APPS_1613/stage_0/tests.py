import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n0 2 2 1\n') == '2\n'
    assert solve('8\n0 8 8 8 0 4 4 2\n') == '4\n'
    assert solve('5\n0 0 0 1 1\n') == '2\n'
    assert solve('6\n0 0 0 3 0 0\n') == '1\n'
    assert solve('10\n0 10 10 0 0 3 3 0 0 0\n') == '3\n'
    assert solve('10\n0 9 9 9 9 0 8 8 8 8\n') == '3\n'
    assert solve('15\n0 0 6 6 0 0 0 0 4 0 0 0 9 0 0\n') == '4\n'
    assert solve('21\n0 11 11 11 11 0 7 0 12 12 12 12 12 0 19 19 19 0 1 1 1\n') == '11\n'
    assert solve('24\n0 0 6 6 6 0 22 22 0 23 23 0 19 19 19 19 0 0 17 0 0 3 3 3\n') == '14\n'
    assert solve('15\n1 1 1 1 5 5 5 4 4 4 3 3 3 2 7\n') == '0\n'
    assert solve('1\n1\n') == '0\n'
    assert solve('21\n11 0 0 0 0 7 0 12 0 0 0 0 0 19 0 0 0 1 0 0 0\n') == '4\n'
    assert solve('24\n6 6 0 0 0 22 0 0 23 0 0 19 0 0 0 0 17 17 0 3 3 0 0 0\n') == '7\n'
    assert solve('6\n4 4 2 6 6 6\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
