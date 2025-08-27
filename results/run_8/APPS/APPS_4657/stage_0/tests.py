import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n5 3\n7 18 3 14 1\n5 4\n1 2 3 4 5\n6 2\n1 2 8 4 10 2\n') == 'YES\n1 3 5\nNO\nNO\n'
    assert solve('1\n1 1\n2\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
