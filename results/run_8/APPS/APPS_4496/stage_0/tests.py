import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('25\n') == 'Christmas\n'
    assert solve('22\n') == 'Christmas Eve Eve Eve\n'
    assert solve('23\n') == 'Christmas Eve Eve\n'
    assert solve('24\n') == 'Christmas Eve\n'
    print('OK')

if __name__ == '__main__':
    main()
