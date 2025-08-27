import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n4 1\n4 2\n1 3\n1 5\n') == '3\n'
    assert solve('4\n1 2\n4 3\n1 4\n') == '2\n'
    assert solve('10\n4 3\n2 6\n10 1\n5 7\n5 8\n10 6\n5 9\n9 3\n2 9\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
