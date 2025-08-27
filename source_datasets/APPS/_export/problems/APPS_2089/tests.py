import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 4 1 5\n1 2\n2 3\n3 4\n4 5\n') == '0\n'
    assert solve('5 4 3 5\n1 2\n2 3\n3 4\n4 5\n') == '5\n'
    assert solve('5 6 1 5\n1 2\n1 3\n1 4\n4 5\n3 5\n2 5\n') == '3\n'
    assert solve('2 1 2 1\n1 2\n') == '0\n'
    assert solve('3 2 2 3\n1 2\n2 3\n') == '1\n'
    assert solve('3 2 1 3\n1 2\n2 3\n') == '0\n'
    assert solve('3 3 2 3\n1 2\n2 3\n1 3\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
