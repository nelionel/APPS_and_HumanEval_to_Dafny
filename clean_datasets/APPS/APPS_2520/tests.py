import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 4 1\n2 1\n1 3\n3 2\n3 4\n4 1\n') == '0 1 0 1\n'
    assert solve('5 10 0\n1 2\n1 3\n1 4\n1 5\n3 2\n2 4\n2 5\n4 3\n5 3\n4 5\n') == '0 0 0 0 0\n'
    assert solve('10 9 3\n10 1\n6 7\n8 2\n2 5\n8 4\n7 3\n10 9\n6 4\n5 8\n2 6\n7 5\n3 1\n') == '1 3 5 4 3 3 3 3 1 0\n'
    print('OK')

if __name__ == '__main__':
    main()
