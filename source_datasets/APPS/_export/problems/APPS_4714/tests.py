import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('11009 11332\n') == '4\n'
    assert solve('31415 92653\n') == '612\n'
    print('OK')

if __name__ == '__main__':
    main()
