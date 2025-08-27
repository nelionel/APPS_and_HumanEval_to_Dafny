import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 3\n11 11\n30 20\n') == '3\n0\n4\n'
    assert solve('1\n1 139282\n') == '529\n'
    assert solve('1\n1999 1998\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
