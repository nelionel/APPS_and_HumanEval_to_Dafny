import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n1 2\n2 3\n2 4\n2 10\n1 100\n3 1\n') == '100 110 111 110\n'
    assert solve('6 2\n1 2\n1 3\n2 4\n3 6\n2 5\n1 10\n1 10\n') == '20 20 20 20 20 20\n'
    print('OK')

if __name__ == '__main__':
    main()
