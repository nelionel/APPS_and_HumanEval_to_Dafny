import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4 5\n1 1 1 1\n1 0 1 1\n1 1 0 0\n1 1\n3 1\n1 3\n2 4\n3 2\n') == '3 3 1 '
    assert solve('4 3 4\n0 1 1\n1 0 1\n1 1 1\n0 0 0\n1 2\n2 1\n3 1\n1 3\n') == '0 2 3 0 '
    assert solve('2 1 1\n1\n1\n1 1\n') == '0 1 '
    assert solve('3 3 1\n1 1 1\n1 1 1\n1 1 1\n3 1\n') == '1 1 0 '
    assert solve('3 2 1\n0 1\n1 0\n1 1\n1 2\n') == '0 0 1 '
    assert solve('5 5 5\n0 1 1 1 0\n1 1 0 1 1\n1 1 1 1 1\n0 1 1 1 1\n1 0 0 1 1\n4 5\n4 5\n1 3\n5 4\n1 2\n') == '1 4 5 3 2 '
    assert solve('4 5 6\n1 1 1 1 1\n1 1 1 0 1\n1 0 1 1 1\n1 0 1 1 1\n2 3\n2 5\n1 2\n4 5\n4 5\n4 1\n') == '5 4 5 2 '
    assert solve('7 6 5\n0 1 0 1 1 1\n0 1 1 0 1 1\n1 0 1 1 1 0\n1 0 1 1 1 1\n1 1 1 1 1 0\n1 1 1 0 1 0\n1 0 1 0 0 0\n4 1\n2 6\n7 3\n7 1\n5 3\n') == '1 2 4 4 3 4 2 '
    assert solve('3 3 4\n1 1 1\n0 0 0\n1 1 1\n1 1\n3 1\n3 2\n3 3\n') == '3 0 1 '
    assert solve('10 1 10\n0\n0\n0\n0\n0\n0\n1\n0\n1\n0\n7 1\n9 1\n9 1\n7 1\n9 1\n9 1\n9 1\n7 1\n9 1\n9 1\n') == '0 0 0 0 0 0 7 0 3 0 '
    assert solve('2 1 1\n1\n1\n1 1\n') == '0 1 '
    assert solve('2 1 1\n1\n1\n2 1\n') == '1 0 '
    assert solve('3 1 2\n1\n1\n0\n1 1\n2 1\n') == '1 1 0 '
    assert solve('3 1 2\n1\n0\n1\n1 1\n3 1\n') == '1 0 1 '
    assert solve('3 1 2\n0\n1\n1\n2 1\n3 1\n') == '0 1 1 '
    print('OK')

if __name__ == '__main__':
    main()
