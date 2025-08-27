import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 4 2\n2\n1 1 -8\n2\n') == '4 2\n1 -3\n'
    assert solve('4\n1 -1000000000 1000000000\n1 -1000000000 1000000000\n1 -1000000000 1000000000\n2\n') == '-1000000000 3000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
