import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 5\n') == 'Possible\n'
    assert solve('1 1\n') == 'Impossible\n'
    print('OK')

if __name__ == '__main__':
    main()
