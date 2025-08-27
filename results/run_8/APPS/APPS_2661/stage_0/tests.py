import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n0 1\n1 0\n1 1\n1 0\n') == '1 1\n1 0\n'
    assert solve('2\n1 1\n1 0\n15 15\n15 11\n') == '15 11\n15 11\n'
    print('OK')

if __name__ == '__main__':
    main()
