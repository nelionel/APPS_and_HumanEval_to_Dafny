import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 11\n1 2\n1 3\n1 4\n1 5\n1 6\n2 4\n2 5\n2 6\n3 4\n3 5\n3 6\n') == '1 2 2 3 3 3 '
    assert solve('4 6\n1 2\n1 3\n1 4\n2 3\n2 4\n3 4\n') == '-1\n'
    assert solve('3 0\n') == '-1\n'
    assert solve('3 3\n1 2\n2 3\n1 3\n') == '1 2 3 '
    assert solve('6 9\n1 4\n1 5\n1 6\n2 4\n2 5\n2 6\n3 4\n3 5\n3 6\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
