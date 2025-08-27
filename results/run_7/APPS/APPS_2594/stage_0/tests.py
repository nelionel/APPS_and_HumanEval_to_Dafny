import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 1\n1 3\n2 2\n3 3\n5 3\n') == '1\n2\n2\n5\n8\n'
    assert solve('2\n1329 2007\n179 57\n') == '1333652\n5102\n'
    print('OK')

if __name__ == '__main__':
    main()
