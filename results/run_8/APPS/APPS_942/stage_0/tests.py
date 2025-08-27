import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n0 0 0\n') == 'Possible\n1 1 1 '
    assert solve('5\n3 3 2 2 2\n') == 'Possible\n1 1 2 2 2 '
    assert solve('4\n0 1 2 3\n') == 'Impossible\n'
    assert solve('3\n1 0 2\n') == 'Impossible\n'
    assert solve('3\n2 1 1\n') == 'Possible\n1 2 2 '
    assert solve('4\n2 0 0 2\n') == 'Impossible\n'
    assert solve('5\n1 0 3 1 2\n') == 'Impossible\n'
    assert solve('4\n2 2 2 2\n') == 'Possible\n1 1 2 2 '
    assert solve('10\n7 7 7 7 7 9 8 8 7 9\n') == 'Possible\n4 4 4 5 5 1 3 3 5 2 '
    assert solve('1\n0\n') == 'Possible\n1 '
    assert solve('36\n34 35 34 34 32 32 35 34 34 32 33 35 33 35 35 34 35 33 34 35 34 35 35 35 34 35 32 35 33 35 33 33 35 35 35 34\n') == 'Possible\n17 1 17 18 24 24 2 18 19 24 22 3 22 4 5 19 6 22 20 7 20 8 9 10 21 11 24 12 23 13 23 23 14 15 16 21 '
    assert solve('2\n0 1\n') == 'Impossible\n'
    assert solve('2\n1 1\n') == 'Possible\n1 2 '
    assert solve('2\n1 0\n') == 'Impossible\n'
    assert solve('2\n0 0\n') == 'Possible\n1 1 '
    assert solve('10\n9 7 7 7 7 7 7 7 7 6\n') == 'Impossible\n'
    assert solve('8\n5 6 7 5 5 5 5 5\n') == 'Impossible\n'
    assert solve('10\n7 9 9 8 9 7 7 9 7 7\n') == 'Impossible\n'
    assert solve('8\n7 5 7 5 5 5 6 5\n') == 'Impossible\n'
    assert solve('10\n9 8 9 9 9 9 9 9 9 9\n') == 'Impossible\n'
    print('OK')

if __name__ == '__main__':
    main()
