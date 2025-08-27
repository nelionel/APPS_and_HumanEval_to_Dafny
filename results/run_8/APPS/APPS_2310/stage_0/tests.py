import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n\n3 4\n2 3 2 1\n1 0\n0 0\n\n5 5\n1 2 1 3 1\n3 0\n0 0\n2 1\n4 0\n') == 'YNNY\nYYYNY\n'
    assert solve('4\n\n2 1\n42\n0 0\n\n2 1\n2\n0 0\n\n2 1\n42\n1 0\n\n2 1\n2\n1 0\n') == 'N\nN\nN\nN\n'
    assert solve('5\n\n3 3\n1 1 1\n0 0\n0 1\n\n3 3\n1 1 1\n1 0\n2 1\n\n3 3\n1 1 1\n1 0\n0 1\n\n3 3\n1 1 1\n0 0\n1 0\n\n3 3\n1 1 1\n0 0\n1 1\n') == 'YYY\nYYN\nYYY\nYYY\nYYY\n'
    assert solve('1\n\n4 2\n2 2\n0 0\n0 0\n1 1\n') == 'NY\n'
    print('OK')

if __name__ == '__main__':
    main()
