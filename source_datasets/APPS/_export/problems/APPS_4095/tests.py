import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 4\n2 4 5 3 1\n') == '4\n'
    assert solve('5 5\n1 2 3 4 5\n') == '1\n'
    assert solve('15 8\n1 15 2 14 3 13 4 8 12 5 11 6 10 7 9\n') == '48\n'
    assert solve('1 1\n1\n') == '1\n'
    assert solve('2 1\n1 2\n') == '2\n'
    assert solve('2 1\n2 1\n') == '2\n'
    assert solve('2 2\n1 2\n') == '1\n'
    assert solve('2 2\n2 1\n') == '1\n'
    assert solve('3 1\n1 2 3\n') == '2\n'
    assert solve('3 1\n1 3 2\n') == '2\n'
    assert solve('3 1\n2 1 3\n') == '3\n'
    assert solve('3 1\n2 3 1\n') == '2\n'
    assert solve('3 1\n3 1 2\n') == '3\n'
    assert solve('3 1\n3 2 1\n') == '2\n'
    assert solve('5 2\n2 1 3 4 5\n') == '3\n'
    assert solve('6 3\n3 6 1 4 2 5\n') == '6\n'
    assert solve('7 4\n1 7 6 4 2 3 5\n') == '10\n'
    assert solve('8 7\n2 3 6 8 7 5 4 1\n') == '4\n'
    assert solve('9 9\n6 4 8 5 1 7 2 9 3\n') == '1\n'
    assert solve('10 1\n6 9 8 10 4 3 7 1 5 2\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
