import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0 0\n1 1\n2 2\n') == '5\n0 0\n1 0\n1 1\n1 2\n2 2\n'
    assert solve('0 0\n2 0\n1 1\n') == '4\n0 0\n1 0\n1 1\n2 0\n'
    assert solve('0 0\n0 1\n0 2\n') == '3\n0 0\n0 1\n0 2\n'
    assert solve('0 0\n5 0\n10 0\n') == '11\n0 0\n1 0\n2 0\n3 0\n4 0\n5 0\n6 0\n7 0\n8 0\n9 0\n10 0\n'
    assert solve('0 0\n1 2\n2 1\n') == '5\n0 0\n1 0\n1 1\n1 2\n2 1\n'
    assert solve('0 0\n5 0\n0 6\n') == '12\n0 0\n0 1\n0 2\n0 3\n0 4\n0 5\n0 6\n1 0\n2 0\n3 0\n4 0\n5 0\n'
    assert solve('1 0\n0 1\n10 10\n') == '21\n0 1\n1 0\n1 1\n1 2\n1 3\n1 4\n1 5\n1 6\n1 7\n1 8\n1 9\n1 10\n2 10\n3 10\n4 10\n5 10\n6 10\n7 10\n8 10\n9 10\n10 10\n'
    assert solve('0 0\n0 1\n1 0\n') == '3\n0 0\n0 1\n1 0\n'
    assert solve('0 0\n0 1\n1 1\n') == '3\n0 0\n0 1\n1 1\n'
    assert solve('0 0\n1 1\n1 0\n') == '3\n0 0\n1 0\n1 1\n'
    assert solve('1 1\n1 0\n0 1\n') == '3\n0 1\n1 0\n1 1\n'
    assert solve('1 0\n1 2\n1 1\n') == '3\n1 0\n1 1\n1 2\n'
    assert solve('1 1\n0 1\n0 2\n') == '3\n0 1\n0 2\n1 1\n'
    assert solve('2 1\n1 0\n1 1\n') == '3\n1 0\n1 1\n2 1\n'
    assert solve('1 0\n2 2\n1 1\n') == '4\n1 0\n1 1\n1 2\n2 2\n'
    assert solve('0 2\n0 0\n1 1\n') == '4\n0 0\n0 1\n0 2\n1 1\n'
    assert solve('2 2\n1 1\n2 1\n') == '3\n1 1\n2 1\n2 2\n'
    assert solve('2 2\n1 2\n0 2\n') == '3\n0 2\n1 2\n2 2\n'
    assert solve('1 0\n2 1\n0 0\n') == '4\n0 0\n1 0\n1 1\n2 1\n'
    assert solve('1 1\n0 0\n1 2\n') == '4\n0 0\n1 0\n1 1\n1 2\n'
    print('OK')

if __name__ == '__main__':
    main()
