import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1000\n') == 'ABC\n'
    assert solve('2000\n') == 'ARC\n'
    print('OK')

if __name__ == '__main__':
    main()
