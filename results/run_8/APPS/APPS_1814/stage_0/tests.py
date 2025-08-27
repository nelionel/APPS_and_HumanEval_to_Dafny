import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 6 1 1 3\n2\n5\n3\n1 1 5 6\n1 3 5 4\n3 3 5 3\n') == '7\n5\n4\n'
    assert solve('2 2 0 1 1\n\n1\n1\n1 2 2 2\n') == '3\n'
    assert solve('4 4 1 0 1\n4\n\n5\n1 1 2 2\n1 3 2 2\n3 3 4 3\n3 2 2 2\n1 2 2 3\n') == '6\n4\n3\n5\n4\n'
    assert solve('10 10 1 8 4\n10\n2 3 4 5 6 7 8 9\n10\n1 1 3 1\n2 1 7 1\n1 1 9 1\n7 1 4 1\n10 1 7 1\n2 1 7 1\n3 1 2 1\n5 1 2 1\n10 1 5 1\n6 1 9 1\n') == '3\n4\n4\n3\n3\n4\n3\n3\n4\n3\n'
    assert solve('2 5 1 0 1\n2\n\n1\n1 4 1 5\n') == '1\n'
    assert solve('2 10 1 1 1\n1\n10\n1\n1 5 1 8\n') == '3\n'
    assert solve('4 4 1 0 1\n1\n\n1\n1 2 1 4\n') == '2\n'
    assert solve('2 4 1 1 1\n1\n2\n1\n2 3 2 4\n') == '1\n'
    assert solve('1000 1000 1 1 10\n1\n2\n1\n1 900 1 1000\n') == '100\n'
    assert solve('2 4 1 1 1\n1\n4\n1\n1 2 1 3\n') == '1\n'
    assert solve('5 5 1 1 1\n3\n2\n1\n1 5 1 1\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
