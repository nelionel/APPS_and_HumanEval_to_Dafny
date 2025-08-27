import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('20 2 5\n') == '84\n'
    assert solve('10 1 2\n') == '13\n'
    assert solve('100 4 16\n') == '4554\n'
    print('OK')

if __name__ == '__main__':
    main()
