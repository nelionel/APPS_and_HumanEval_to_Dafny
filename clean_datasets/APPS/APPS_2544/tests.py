import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n5\n1 2\n1 3\n2 4\n2 5\n6\n1 2\n1 3\n1 4\n2 5\n2 6\n') == '1 2\n1 2\n5 2\n5 1\n'
    assert solve('15\n4\n1 2\n2 3\n3 4\n4\n1 2\n2 4\n3 4\n4\n1 2\n1 3\n1 4\n4\n1 3\n2 3\n4 3\n4\n1 4\n3 4\n2 3\n4\n4 1\n3 2\n2 1\n5\n1 2\n2 3\n3 4\n4 5\n5\n1 2\n2 3\n4 1\n5 1\n5\n1 2\n3 1\n4 1\n1 5\n6\n1 2\n2 3\n3 4\n4 5\n5 6\n6\n1 3\n2 3\n3 4\n4 5\n4 6\n3\n1 2\n1 3\n3\n2 1\n2 3\n3\n3 1\n3 2\n4\n1 2\n2 3\n2 4\n') == '4 3\n4 2\n3 4\n3 2\n1 2\n1 2\n1 3\n1 3\n2 3\n2 4\n3 2\n3 1\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n5 4\n5 3\n5 4\n5 3\n1 2\n1 2\n1 2\n1 2\n1 3\n1 3\n1 2\n1 2\n'
    print('OK')

if __name__ == '__main__':
    main()
