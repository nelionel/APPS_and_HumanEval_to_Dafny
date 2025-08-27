import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3\n1 3\n2 5\n4 5\n') == '2\n0 1 0 1 0\n'
    assert solve('4 2\n1 4\n2 4\n') == '3\n0 1 2 0\n'
    assert solve('1 1\n1 1\n') == '1\n0\n'
    assert solve('2 1\n2 2\n') == '1\n0 0\n'
    assert solve('5 6\n2 4\n2 3\n1 4\n3 4\n2 5\n1 3\n') == '2\n0 1 0 1 0\n'
    assert solve('8 3\n2 3\n2 8\n3 6\n') == '2\n0 1 0 1 0 1 0 1\n'
    assert solve('10 10\n1 9\n4 8\n4 8\n5 9\n1 9\n3 8\n1 6\n1 9\n1 6\n6 9\n') == '4\n0 1 2 3 0 1 2 3 0 1\n'
    assert solve('3 6\n1 3\n1 3\n1 1\n1 1\n3 3\n3 3\n') == '1\n0 0 0\n'
    assert solve('3 3\n1 3\n2 2\n1 3\n') == '1\n0 0 0\n'
    assert solve('6 8\n3 5\n3 6\n4 6\n2 5\n2 5\n1 3\n3 6\n3 5\n') == '3\n0 1 2 0 1 2\n'
    assert solve('10 4\n4 10\n4 6\n6 8\n1 10\n') == '3\n0 1 2 0 1 2 0 1 2 0\n'
    assert solve('9 1\n1 1\n') == '1\n0 0 0 0 0 0 0 0 0\n'
    assert solve('3 8\n2 3\n1 3\n1 2\n2 3\n1 3\n2 2\n1 2\n1 2\n') == '1\n0 0 0\n'
    assert solve('3 8\n1 2\n1 2\n1 1\n2 3\n2 3\n1 1\n1 3\n1 3\n') == '1\n0 0 0\n'
    assert solve('7 3\n7 7\n3 7\n5 7\n') == '1\n0 0 0 0 0 0 0\n'
    assert solve('9 9\n4 5\n5 8\n1 8\n4 8\n3 4\n7 8\n1 4\n7 8\n6 7\n') == '2\n0 1 0 1 0 1 0 1 0\n'
    assert solve('10 10\n1 5\n7 10\n2 10\n2 5\n2 9\n5 9\n3 10\n4 9\n6 9\n2 7\n') == '4\n0 1 2 3 0 1 2 3 0 1\n'
    assert solve('8 7\n5 8\n3 7\n1 8\n3 4\n2 8\n2 7\n4 6\n') == '2\n0 1 0 1 0 1 0 1\n'
    assert solve('10 3\n2 4\n8 10\n4 6\n') == '3\n0 1 2 0 1 2 0 1 2 0\n'
    assert solve('5 8\n3 4\n1 5\n3 4\n3 5\n3 4\n1 4\n1 5\n2 5\n') == '2\n0 1 0 1 0\n'
    print('OK')

if __name__ == '__main__':
    main()
