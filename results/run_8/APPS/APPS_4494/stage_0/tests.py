import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('ABC\n') == 'ARC\n'
    assert solve('ARC\n') == 'ABC\n'
    assert solve('ARC\n') == 'ABC\n'
    assert solve('ARC\n') == 'ABC\n'
    print('OK')

if __name__ == '__main__':
    main()
