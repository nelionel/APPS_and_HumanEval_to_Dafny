import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2\n') == '7\n'
    assert solve('10 0\n') == '100\n'
    assert solve('31415 9265\n') == '287927211\n'
    print('OK')

if __name__ == '__main__':
    main()
