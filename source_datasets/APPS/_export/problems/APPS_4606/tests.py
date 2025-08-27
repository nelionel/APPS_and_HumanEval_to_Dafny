import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('100\n') == 'ABC100\n'
    assert solve('425\n') == 'ABC425\n'
    assert solve('999\n') == 'ABC999\n'
    print('OK')

if __name__ == '__main__':
    main()
