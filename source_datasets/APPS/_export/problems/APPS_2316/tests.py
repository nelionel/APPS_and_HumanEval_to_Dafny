import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n100 3 4\n189 3 4\n64 2 3\n63 2 3\n30 27 7\n10 9 1\n69117 21 2\n') == 'YES\nNO\nNO\nYES\nYES\nYES\nYES\n'
    assert solve('5\n1 30 0\n1 0 0\n100000 30 30\n10 1 1\n8 30 1\n') == 'NO\nNO\nYES\nYES\nYES\n'
    assert solve('1\n1 0 0\n') == 'NO\n'
    assert solve('1\n21 1 2\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
