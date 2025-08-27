import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10\n') == '9\n'
    assert solve('1\n') == '1\n'
    assert solve('999\n') == '961\n'
    print('OK')

if __name__ == '__main__':
    main()
