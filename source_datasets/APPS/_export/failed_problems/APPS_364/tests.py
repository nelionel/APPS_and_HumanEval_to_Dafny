import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 1\n2 1 4 2\n') == '2\n'
    assert solve('5 2\n2 2 4 5 3\n') == '-1\n'
    assert solve('3 10\n1 2 3\n') == '4\n'
    assert solve('1 1\n2\n') == '3\n'
    assert solve('1 2\n2\n') == '-1\n'
    assert solve('10 6\n8 5 1 6 6 5 10 6 9 8\n') == '-1\n'
    assert solve('7 2\n1 2 2 1 1 1 1\n') == '-1\n'
    assert solve('8 2\n1 1 3 2 3 2 3 2\n') == '3\n'
    assert solve('10 9\n6 4 7 1 8 9 5 9 4 5\n') == '-1\n'
    assert solve('6 1\n2 3 3 1 1 2\n') == '3\n'
    assert solve('4 1\n2 1 1 2\n') == '-1\n'
    assert solve('5 1\n3 2 1 2 1\n') == '2\n'
    assert solve('5 3\n1 2 3 2 3\n') == '2\n'
    assert solve('1 1000000\n1\n') == '2\n'
    assert solve('6 3\n1 2 3 2 3 2\n') == '2\n'
    assert solve('3 2\n1 2 3\n') == '1\n'
    assert solve('6 2\n5 3 2 4 4 2\n') == '-1\n'
    assert solve('6 1\n5 2 1 4 2 1\n') == '2\n'
    assert solve('6 1\n2 2 2 1 1 1\n') == '2\n'
    assert solve('5 2\n3 1 1 2 2\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
