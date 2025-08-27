import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n7 22 1\n7 22 2\n7 22 3\n') == '9\n13\n15\n'
    assert solve('5\n42 42 42\n43 43 43\n44 44 44\n45 45 45\n46 46 46\n') == '187\n87\n139\n128\n141\n'
    print('OK')

if __name__ == '__main__':
    main()
