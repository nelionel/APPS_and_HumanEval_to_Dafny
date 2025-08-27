import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1\n8\n6\n4 3 6 6 2 9\n4\n4 5 6 7\n5\n7 5 2 2 4\n') == 'YES\nYES\nYES\nNO\n'
    assert solve('1\n5\n2 6 2 4 5\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
