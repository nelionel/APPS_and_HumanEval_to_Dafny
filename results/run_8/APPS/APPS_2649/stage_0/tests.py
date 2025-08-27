import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 1\n2 4\n3 2\n') == '4\n'
    assert solve('2\n1 1\n1 1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
