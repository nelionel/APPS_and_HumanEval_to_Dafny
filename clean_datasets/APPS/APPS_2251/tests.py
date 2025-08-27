import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 5\n1 2 1\n1 2 2\n2 3 1\n2 3 3\n2 4 3\n3\n1 2\n3 4\n1 4\n') == '2\n1\n0\n'
    assert solve('5 7\n1 5 1\n2 5 1\n3 5 1\n4 5 1\n1 2 2\n2 3 2\n3 4 2\n5\n1 5\n5 1\n2 5\n1 5\n1 4\n') == '1\n1\n1\n1\n2\n'
    assert solve('2 1\n1 2 1\n1\n1 2\n') == '1\n'
    assert solve('2 3\n1 2 3\n1 2 2\n1 2 1\n1\n1 2\n') == '3\n'
    assert solve('2 5\n1 2 1\n1 2 2\n1 2 3\n1 2 4\n1 2 5\n1\n1 2\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
