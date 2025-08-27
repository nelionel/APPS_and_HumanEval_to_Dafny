import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2\n2 3\n4\n2 2 8 8\n3\n3 3 3\n4\n5 5 5 5\n4\n1 1 1 1\n') == 'YES\nNO\nYES\nNO\nNO\n'
    assert solve('1\n1\n114\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
