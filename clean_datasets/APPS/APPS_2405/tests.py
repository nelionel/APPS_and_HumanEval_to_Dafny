import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2 2 1 8\n1 1 2\n1 5 3\n1 2 1\n2 2\n1 4 2\n1 3 2\n2 1\n2 3\n') == '3\n6\n4\n'
    assert solve('5 4 10 1 6\n1 1 5\n1 5 5\n1 3 2\n1 5 2\n2 1\n2 2\n') == '7\n1\n'
    assert solve('1 1 2 1 1\n2 1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
