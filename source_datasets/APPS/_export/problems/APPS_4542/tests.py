import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('BBBWW\n') == '1\n'
    assert solve('WWWWWW\n') == '0\n'
    assert solve('WBWBWBWBWB\n') == '9\n'
    print('OK')

if __name__ == '__main__':
    main()
