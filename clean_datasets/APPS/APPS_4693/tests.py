import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 3\n') == '9\n'
    assert solve('6 4\n') == 'error\n'
    print('OK')

if __name__ == '__main__':
    main()
