import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 4\n1 2 3 3 1 4 3\n3 1\n2 3\n2 4\n') == '5\n4\n2\n0\n'
    assert solve('10 5\n3 1 5 3 1 5 1 2 4 2\n4 5\n4 3\n4 2\n4 1\n') == '9\n9\n8\n6\n0\n'
    assert solve('10 10\n2 10 8 7 9 3 4 6 5 1\n10 4\n10 1\n10 6\n10 8\n10 2\n10 9\n10 7\n10 3\n10 5\n') == '9\n9\n9\n8\n7\n6\n6\n4\n2\n0\n'
    assert solve('2 2\n1 2\n2 1\n') == '1\n0\n'
    print('OK')

if __name__ == '__main__':
    main()
