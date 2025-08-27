import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 5\n1 2\n1 3\n1 4\n2 3\n2 4') == '3\n'
    assert solve('4 6\n1 2\n1 4\n2 3\n2 4\n3 2\n3 4') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
