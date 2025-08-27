import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n1 2 3 4\n1 3\n2 3\n2 4\n') == '2\n'
    assert solve('6 5\n8 6 9 1 2 1\n1 3\n4 2\n4 3\n4 6\n4 6\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
