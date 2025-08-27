import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3 3\n2 2\n1 1\n1 3\n') == '3\n'
    assert solve('3 3 4\n3 3\n3 1\n1 1\n1 2\n') == '3\n'
    assert solve('5 5 10\n2 5\n4 3\n2 3\n5 5\n2 2\n5 4\n5 3\n5 1\n3 5\n1 4\n') == '6\n'
    print('OK')

if __name__ == '__main__':
    main()
