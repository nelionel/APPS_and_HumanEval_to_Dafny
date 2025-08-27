import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n1 2 3 1 2 3 4\n') == '2\n3 4 '
    assert solve('4\n1 1 1 1\n') == '4\n1 1 1 1 '
    assert solve('5\n1 2 3 4 5\n') == '1\n5 '
    assert solve('5\n1 2 1 2 1\n') == '3\n2 2 1 '
    assert solve('1\n1\n') == '1\n1 '
    assert solve('48\n1 2 3 4 1 2 3 1 1 2 3 1 2 3 4 1 1 2 3 4 1 2 3 4 1 2 3 4 1 1 2 1 2 1 2 1 1 2 1 2 1 2 3 1 2 1 2 1\n') == '20\n4 3 1 3 4 1 4 4 4 1 2 2 2 1 2 2 3 2 2 1 '
    assert solve('2\n1 2\n') == '1\n2 '
    assert solve('3\n1 1 2\n') == '2\n1 2 '
    assert solve('4\n1 1 2 3\n') == '2\n1 3 '
    assert solve('8\n1 2 3 1 2 3 4 5\n') == '2\n3 5 '
    assert solve('5\n1 1 1 2 3\n') == '3\n1 1 3 '
    print('OK')

if __name__ == '__main__':
    main()
