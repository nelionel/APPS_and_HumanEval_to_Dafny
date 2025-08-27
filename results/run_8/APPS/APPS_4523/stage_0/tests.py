import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n3\n1 2 2\n4\n5 5 5 5\n3\n1 2 4\n4\n1 3 4 4\n1\n100\n') == 'YES\nYES\nNO\nNO\nYES\n'
    assert solve('2\n3\n1 2 2\n4\n5 5 5 5\n') == 'YES\nYES\n'
    assert solve('2\n3\n1 2 3\n4\n1 2 3 4\n') == 'YES\nYES\n'
    print('OK')

if __name__ == '__main__':
    main()
