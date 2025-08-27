import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1\n4 1 5\n') == '5\n'
    assert solve('8 9\n7 9 3 2 3 8 4 6\n') == '0\n'
    assert solve('3 0\n1000000000 1000000000 1000000000\n') == '3000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
