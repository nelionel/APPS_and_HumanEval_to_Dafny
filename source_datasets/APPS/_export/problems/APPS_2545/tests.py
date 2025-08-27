import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n6 9\n1 1\n1 2\n') == 'YES\nNO\nYES\n'
    assert solve('1\n69 69\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
