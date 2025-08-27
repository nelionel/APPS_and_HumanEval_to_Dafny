import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3 5\n4 4\n3 5\n2 4\n3 4\n3 5\n') == '0\n1\n2\n2\n1\n'
    assert solve('50 50 1\n1 50\n') == '49\n'
    print('OK')

if __name__ == '__main__':
    main()
