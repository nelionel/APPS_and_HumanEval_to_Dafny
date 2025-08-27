import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n5\n5 3 2 1 4\n6\n2 2 2 2 2 2\n2\n2 1\n') == 'YES\nYES\nNO\n'
    assert solve('5\n2\n1 1\n2\n1 1000000000\n2\n1000000000 1\n2\n1000000000 1000000000\n2\n228 1337\n') == 'YES\nYES\nNO\nYES\nYES\n'
    print('OK')

if __name__ == '__main__':
    main()
