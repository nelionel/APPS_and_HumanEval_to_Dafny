import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 4\n1 2\n2 3\n3 4\n4 2\n') == 'Yes\n1\n2\n2\n'
    assert solve('6 9\n3 4\n6 1\n2 4\n5 3\n4 6\n1 5\n6 2\n4 5\n5 6\n') == 'Yes\n6\n5\n5\n1\n1\n'
    print('OK')

if __name__ == '__main__':
    main()
