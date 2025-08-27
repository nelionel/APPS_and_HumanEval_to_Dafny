import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 4 5\n0 1 1 0\n1 0 0 1\n0 1 1 0\n1 0 0 1\n0 0 0 0\n1 1\n1 4\n1 1\n4 2\n4 3\n') == '3\n4\n3\n3\n4\n'
    assert solve('2 2 10\n1 1\n0 1\n1 1\n2 1\n1 1\n2 2\n1 1\n2 1\n2 2\n2 2\n1 1\n1 1\n') == '1\n2\n2\n2\n1\n1\n1\n1\n2\n1\n'
    assert solve('2 2 10\n1 1\n0 1\n2 2\n2 2\n1 1\n2 1\n2 1\n1 1\n1 1\n2 1\n1 1\n2 1\n') == '2\n2\n1\n2\n1\n2\n1\n2\n2\n2\n'
    assert solve('5 5 30\n0 1 1 1 0\n1 1 0 1 1\n0 1 1 1 1\n0 0 1 1 0\n0 0 0 0 0\n3 2\n2 2\n2 2\n4 3\n1 4\n3 2\n4 1\n2 4\n1 4\n2 1\n5 2\n4 1\n4 1\n5 1\n2 4\n2 4\n4 4\n1 2\n3 1\n4 5\n1 2\n2 3\n1 1\n5 1\n3 4\n1 1\n5 4\n1 5\n5 4\n2 2\n') == '3\n3\n3\n3\n3\n4\n4\n4\n4\n4\n4\n4\n4\n4\n4\n4\n4\n4\n5\n5\n5\n5\n5\n5\n4\n3\n3\n4\n4\n4\n'
    assert solve('1 1 10\n0\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n') == '1\n0\n1\n0\n1\n0\n1\n0\n1\n0\n'
    assert solve('1 1 3\n1\n1 1\n1 1\n1 1\n') == '0\n1\n0\n'
    assert solve('1 5 5\n0 0 0 0 0\n1 2\n1 1\n1 4\n1 5\n1 3\n') == '1\n2\n2\n2\n5\n'
    assert solve('5 1 5\n0\n0\n0\n0\n0\n1 1\n2 1\n3 1\n4 1\n5 1\n') == '1\n1\n1\n1\n1\n'
    assert solve('1 1 1\n0\n1 1\n') == '1\n'
    assert solve('2 2 1\n1 1\n1 1\n1 1\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
