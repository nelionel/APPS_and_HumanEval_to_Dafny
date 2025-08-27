import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n4 2 5 1 3\n') == '3\n'
    assert solve('4\n4 3 2 1\n') == '4\n'
    assert solve('6\n1 2 3 4 5 6\n') == '1\n'
    assert solve('8\n5 7 4 2 6 8 1 3\n') == '4\n'
    assert solve('1\n1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
