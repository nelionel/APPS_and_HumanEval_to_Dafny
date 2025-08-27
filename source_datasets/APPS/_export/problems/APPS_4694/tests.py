import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n2 3 7 9\n') == '7\n'
    assert solve('8\n3 1 4 1 5 9 2 6\n') == '8\n'
    print('OK')

if __name__ == '__main__':
    main()
