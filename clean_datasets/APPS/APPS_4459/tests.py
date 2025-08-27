import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n3 3 3 3\n') == '1\n'
    assert solve('5\n2 4 1 4 2\n') == '2\n'
    assert solve('6\n1 2 2 3 3 3\n') == '0\n'
    assert solve('1\n1000000000\n') == '1\n'
    assert solve('8\n2 7 1 8 2 8 1 8\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
