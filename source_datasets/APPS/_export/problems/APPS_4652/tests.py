import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n4\n1 2 3 4\n3\n1 3 2\n5\n1 2 3 5 4\n1\n1\n5\n3 2 1 5 4\n') == 'YES\nYES\nNO\nYES\nYES\n'
    assert solve('1\n12\n12 3 4 5 6 7 8 9 10 11 1 2\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
