import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2 1 3 0 1\n') == 'Possible\n4 5 1 3 2 '
    assert solve('9\n0 2 3 4 1 1 0 2 2\n') == 'Possible\n7 6 9 3 4 8 1 5 2 '
    assert solve('4\n0 2 1 1\n') == 'Impossible\n'
    assert solve('5\n1 0 2 1 0\n') == 'Possible\n5 4 3 2 1 '
    assert solve('1\n0\n') == 'Possible\n1 '
    assert solve('5\n3 0 4 1 2\n') == 'Possible\n2 4 5 1 3 '
    assert solve('3\n1 0 0\n') == 'Impossible\n'
    assert solve('7\n3 0 0 4 2 2 1\n') == 'Possible\n3 7 6 1 4 5 2 '
    assert solve('10\n1 0 2 3 3 0 4 4 2 5\n') == 'Possible\n6 1 9 5 8 10 4 7 3 2 '
    assert solve('7\n2 4 3 5 1 6 0\n') == 'Possible\n7 5 1 3 2 4 6 '
    assert solve('10\n6 2 8 1 4 5 7 3 9 3\n') == 'Impossible\n'
    assert solve('5\n2 0 3 1 1\n') == 'Possible\n2 5 1 3 4 '
    assert solve('7\n2 2 3 3 4 0 1\n') == 'Possible\n6 7 2 4 5 1 3 '
    assert solve('11\n3 1 1 1 2 2 0 0 2 1 3\n') == 'Possible\n8 10 9 11 4 6 1 3 5 7 2 '
    assert solve('6\n0 1 2 1 2 0\n') == 'Possible\n6 4 5 1 2 3 '
    assert solve('13\n1 2 0 4 2 1 0 2 0 0 2 3 1\n') == 'Possible\n10 13 11 12 4 8 9 6 5 7 1 2 3 '
    assert solve('12\n1 1 0 2 1 1 2 2 0 2 0 0\n') == 'Possible\n12 6 10 11 5 8 9 2 7 3 1 4 '
    assert solve('16\n4 7 7 9 1 10 8 3 2 5 11 0 9 9 8 6\n') == 'Possible\n12 5 9 8 1 10 16 3 15 14 6 11 13 2 7 4 '
    assert solve('10\n3 4 5 2 7 1 3 0 6 5\n') == 'Possible\n8 6 4 7 2 10 9 5 3 1 '
    assert solve('11\n1 1 3 2 2 2 0 1 0 1 3\n') == 'Possible\n9 10 6 11 8 5 3 2 4 7 1 '
    print('OK')

if __name__ == '__main__':
    main()
