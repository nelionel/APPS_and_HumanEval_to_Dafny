import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('01B0\n') == '00\n'
    assert solve('0BB1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
