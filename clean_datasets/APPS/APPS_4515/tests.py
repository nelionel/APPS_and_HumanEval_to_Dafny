import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n5 3 2 8\n100 101 102 105\n3 2 1 100000000\n10 20 15 14\n101 101 101 3\n') == 'YES\nYES\nNO\nNO\nYES\n'
    assert solve('1\n1 1 1 1111\n') == 'NO\n'
    assert solve('1\n3 798 437 1804\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
