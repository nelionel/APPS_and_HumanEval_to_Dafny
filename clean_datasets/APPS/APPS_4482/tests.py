import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n4 8\n') == '8\n'
    assert solve('3\n1 1 3\n') == '3\n'
    assert solve('3\n4 2 5\n') == '5\n'
    assert solve('4\n-100 -100 -100 -100\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
