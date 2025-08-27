import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1 4\n') == '3\n'
    assert solve('3 3 33\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
