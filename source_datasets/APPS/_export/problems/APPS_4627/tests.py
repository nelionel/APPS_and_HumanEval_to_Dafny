import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n4\n11 14 16 12\n2\n1 8\n4\n1 1 1 1\n4\n1 2 5 6\n2\n12 13\n6\n1 6 3 10 5 8\n6\n1 12 3 10 5 8\n') == 'YES\nNO\nYES\nYES\nYES\nYES\nNO\n'
    assert solve('1\n4\n1 1 1 8\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
