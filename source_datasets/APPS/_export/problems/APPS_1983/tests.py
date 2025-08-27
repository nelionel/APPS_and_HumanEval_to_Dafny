import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n3\n3 2 1\n6\n3 1 4 1 5 9\n') == '3\n5\n'
    assert solve('4\n7\n6 6 8 8 6 6 6\n1\n2\n5\n4 5 9 8 7\n7\n1 2 7 1 6 10 2\n') == '2\n1\n5\n5\n'
    assert solve('2\n5\n5 5 5 5 5\n3\n1 2 5\n') == '1\n3\n'
    assert solve('2\n5\n1 2 3 4 5\n4\n2 3 4 5\n') == '5\n4\n'
    assert solve('1\n3\n1 1 274005660\n') == '2\n'
    assert solve('2\n2\n1 1\n1\n1\n') == '1\n1\n'
    assert solve('2\n4\n1 3 3 3\n3\n1 2 3\n') == '2\n3\n'
    assert solve('2\n3\n1 1 1\n2\n1 1\n') == '1\n1\n'
    assert solve('1\n5\n1 3 4 5 2\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
