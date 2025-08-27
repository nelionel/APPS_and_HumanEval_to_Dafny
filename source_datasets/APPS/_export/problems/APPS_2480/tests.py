import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 4\n1 4 2 3 5\n') == '4\n'
    assert solve('8 4\n4 2 4 2 4 2 4 2\n') == '7\n'
    assert solve('10 7\n14 15 92 65 35 89 79 32 38 46\n') == '8\n'
    print('OK')

if __name__ == '__main__':
    main()
