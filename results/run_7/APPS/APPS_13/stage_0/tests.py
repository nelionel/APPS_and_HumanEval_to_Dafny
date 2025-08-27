import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 2\n5 3\n0\n0\n0\n2 2 1\n1 4\n1 5\n') == '5\n1 2 3 4 5 \n'
    assert solve('9 3\n3 9 5\n0\n0\n3 9 4 5\n0\n0\n1 8\n1 6\n1 2\n2 1 2\n') == '6\n1 2 9 4 5 3 \n'
    assert solve('3 3\n1 2 3\n1 2\n1 3\n1 1\n') == '-1\n'
    assert solve('5 3\n2 1 4\n0\n0\n1 5\n0\n0\n') == '3\n1 2 4 \n'
    assert solve('5 2\n4 1\n0\n1 4\n1 5\n0\n2 1 2\n') == '2\n1 4 \n'
    assert solve('5 2\n4 5\n2 3 4\n1 4\n1 4\n0\n0\n') == '2\n4 5 \n'
    assert solve('6 6\n5 4 3 2 6 1\n1 4\n0\n2 2 6\n2 3 6\n3 3 4 6\n0\n') == '6\n2 6 3 4 1 5 \n'
    assert solve('6 6\n4 1 6 3 2 5\n2 3 5\n4 1 3 4 5\n1 5\n2 3 5\n0\n2 1 5\n') == '6\n5 3 1 4 2 6 \n'
    assert solve('6 5\n2 4 1 3 5\n0\n0\n0\n1 1\n0\n1 3\n') == '5\n1 2 3 4 5 \n'
    assert solve('7 6\n4 3 2 1 6 5\n0\n2 4 5\n1 6\n1 7\n1 6\n0\n1 4\n') == '-1\n'
    assert solve('7 2\n1 5\n5 2 3 4 5 6\n2 1 7\n0\n3 1 2 7\n0\n2 5 7\n0\n') == '-1\n'
    assert solve('7 6\n2 5 3 1 7 6\n1 7\n2 3 7\n0\n0\n0\n1 3\n1 2\n') == '-1\n'
    assert solve('3 3\n1 3 2\n0\n1 3\n1 1\n') == '3\n1 3 2 \n'
    assert solve('10 1\n1\n1 5\n1 3\n0\n1 10\n0\n1 8\n1 1\n2 7 4\n2 6 2\n0\n') == '2\n5 1 \n'
    assert solve('1 1\n1\n0\n') == '1\n1 \n'
    assert solve('2 2\n1 2\n0\n0\n') == '2\n1 2 \n'
    assert solve('2 2\n2 1\n0\n0\n') == '2\n1 2 \n'
    assert solve('2 1\n1\n1 2\n0\n') == '2\n2 1 \n'
    assert solve('2 1\n1\n0\n0\n') == '1\n1 \n'
    assert solve('2 1\n2\n0\n1 1\n') == '2\n1 2 \n'
    print('OK')

if __name__ == '__main__':
    main()
