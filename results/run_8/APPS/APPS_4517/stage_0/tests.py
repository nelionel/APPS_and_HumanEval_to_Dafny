import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 6\n1 2\n1 3\n1 4\n2 5\n2 6\n3 7\n7 8\n7 9\n9 10\n4 3 8 9 10\n3 2 4 6\n3 2 1 5\n3 4 8 2\n2 6 10\n3 5 4 7\n') == 'YES\nYES\nYES\nYES\nNO\nNO\n'
    assert solve('2 3\n1 2\n1 1\n1 2\n2 1 2\n') == 'YES\nYES\nYES\n'
    assert solve('3 7\n1 2\n2 3\n1 1\n1 2\n1 3\n2 1 2\n2 1 3\n2 2 3\n3 1 2 3\n') == 'YES\nYES\nYES\nYES\nYES\nYES\nYES\n'
    print('OK')

if __name__ == '__main__':
    main()
