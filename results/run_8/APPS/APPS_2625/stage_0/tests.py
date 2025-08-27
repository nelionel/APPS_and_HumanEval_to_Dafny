import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 5\n5 2\n3 1\n') == '5\n38\n19\n'
    assert solve('1\n123421 1\n') == '1110781\n'
    print('OK')

if __name__ == '__main__':
    main()
