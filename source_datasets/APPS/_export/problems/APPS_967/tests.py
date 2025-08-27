import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n5 2 1 3 4\n') == '2\n'
    assert solve('3\n1 2 3\n') == '0\n'
    assert solve('4\n4 3 2 1\n') == '3\n'
    assert solve('5\n1 2 5 3 4\n') == '3\n'
    assert solve('1\n1\n') == '0\n'
    assert solve('2\n1 2\n') == '0\n'
    assert solve('2\n2 1\n') == '1\n'
    assert solve('3\n2 1 3\n') == '1\n'
    assert solve('6\n4 5 6 1 2 3\n') == '3\n'
    assert solve('10\n10 5 9 4 1 8 3 7 2 6\n') == '8\n'
    assert solve('3\n1 3 2\n') == '2\n'
    assert solve('3\n3 1 2\n') == '1\n'
    assert solve('4\n1 2 3 4\n') == '0\n'
    assert solve('4\n2 3 1 4\n') == '2\n'
    assert solve('6\n3 2 1 6 4 5\n') == '4\n'
    assert solve('7\n2 3 4 5 6 7 1\n') == '6\n'
    assert solve('8\n2 6 8 3 1 4 7 5\n') == '7\n'
    assert solve('9\n6 7 1 2 3 5 4 8 9\n') == '6\n'
    assert solve('10\n1 2 3 4 5 6 7 8 9 10\n') == '0\n'
    assert solve('10\n6 1 2 3 4 5 7 8 9 10\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
