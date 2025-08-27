import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n6 2 4\n') == '0\n'
    assert solve('5\n9 8 7 3 1\n') == '4\n'
    assert solve('2\n1 1\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
