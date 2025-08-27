import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n2 2 1 3\n') == '7\n'
    assert solve('7\n1 1 1 1 1 1 1\n') == '6\n'
    print('OK')

if __name__ == '__main__':
    main()
