import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 2\n1 4\n4 3\n3 5\n3 6\n5 2\n') == '2\n1 2 1 1 2 '
    assert solve('4 2\n3 1\n1 4\n1 2\n') == '1\n1 1 1 '
    assert solve('10 2\n10 3\n1 2\n1 3\n1 4\n2 5\n2 6\n2 7\n3 8\n3 9\n') == '3\n1 1 2 3 2 3 1 3 1 '
    assert solve('2 0\n2 1\n') == '1\n1 '
    assert solve('2 1\n1 2\n') == '1\n1 '
    assert solve('3 0\n1 2\n1 3\n') == '2\n1 2 '
    assert solve('3 1\n3 2\n2 1\n') == '1\n1 1 '
    assert solve('3 2\n2 1\n1 3\n') == '1\n1 1 '
    assert solve('4 0\n2 3\n2 4\n3 1\n') == '2\n2 1 1 '
    assert solve('4 1\n4 2\n2 1\n3 2\n') == '1\n1 1 1 '
    assert solve('4 2\n1 2\n1 4\n4 3\n') == '1\n1 1 1 '
    assert solve('4 3\n4 1\n3 1\n1 2\n') == '1\n1 1 1 '
    print('OK')

if __name__ == '__main__':
    main()
