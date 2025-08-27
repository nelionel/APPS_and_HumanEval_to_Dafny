import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 3\n2\n1 2\n2 3\n') == 'odd\neven\n'
    assert solve('4\n1 2 4 3\n4\n1 1\n1 4\n1 4\n2 3\n') == 'odd\nodd\nodd\neven\n'
    assert solve('7\n2 6 1 7 4 5 3\n5\n4 5\n7 7\n5 6\n4 5\n4 5\n') == 'odd\nodd\neven\nodd\neven\n'
    assert solve('3\n2 1 3\n3\n2 3\n1 1\n1 3\n') == 'even\neven\nodd\n'
    assert solve('1\n1\n10\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n') == 'even\neven\neven\neven\neven\neven\neven\neven\neven\neven\n'
    print('OK')

if __name__ == '__main__':
    main()
