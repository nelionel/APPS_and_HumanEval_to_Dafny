import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n') == '3\n'
    assert solve('41\n') == '5\n'
    assert solve('79992\n') == '36\n'
    print('OK')

if __name__ == '__main__':
    main()
