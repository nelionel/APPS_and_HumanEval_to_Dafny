import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 4 3\n1 2\n2 3\n3 4\n4 1\n') == '1\n1 3 '
    assert solve('4 5 3\n1 2\n2 3\n3 4\n4 1\n2 4\n') == '2\n3\n2 3 4 '
    assert solve('4 6 3\n1 2\n2 3\n3 4\n4 1\n1 3\n2 4\n') == '2\n3\n1 2 3 '
    assert solve('5 4 5\n1 2\n1 3\n2 4\n2 5\n') == '1\n1 4 5 '
    assert solve('3 3 3\n1 2\n2 3\n3 1\n') == '2\n3\n1 2 3 '
    assert solve('6 6 6\n4 2\n2 5\n5 3\n3 6\n6 1\n1 4\n') == '2\n6\n1 6 3 5 2 4 '
    assert solve('6 6 5\n3 6\n6 5\n5 4\n4 2\n2 1\n1 3\n') == '1\n1 4 6 '
    assert solve('6 15 3\n4 5\n4 6\n4 1\n4 3\n4 2\n5 6\n5 1\n5 3\n5 2\n6 1\n6 3\n6 2\n1 3\n1 2\n3 2\n') == '2\n3\n1 4 5 '
    print('OK')

if __name__ == '__main__':
    main()
