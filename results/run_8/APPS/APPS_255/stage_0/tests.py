import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 4 6 2\n5\n5 1 5 7 9\n') == '3\n'
    assert solve('4\n1 2 3 4\n4\n10 11 12 13\n') == '0\n'
    assert solve('5\n1 1 1 1 1\n3\n1 2 3\n') == '2\n'
    assert solve('1\n1\n1\n1\n') == '1\n'
    assert solve('2\n1 10\n1\n9\n') == '1\n'
    assert solve('4\n4 5 4 4\n5\n5 3 4 2 4\n') == '4\n'
    assert solve('1\n2\n1\n1\n') == '1\n'
    assert solve('1\n3\n2\n3 2\n') == '1\n'
    assert solve('1\n4\n3\n4 4 4\n') == '1\n'
    assert solve('1\n2\n4\n3 1 4 2\n') == '1\n'
    assert solve('1\n4\n5\n2 5 5 3 1\n') == '1\n'
    assert solve('2\n2 2\n1\n2\n') == '1\n'
    assert solve('2\n4 2\n2\n4 4\n') == '1\n'
    assert solve('2\n4 1\n3\n2 3 2\n') == '2\n'
    assert solve('2\n4 3\n4\n5 5 5 6\n') == '1\n'
    assert solve('2\n5 7\n5\n4 6 7 2 5\n') == '2\n'
    assert solve('3\n1 2 3\n1\n1\n') == '1\n'
    assert solve('3\n5 4 5\n2\n2 1\n') == '0\n'
    assert solve('3\n6 3 4\n3\n4 5 2\n') == '3\n'
    assert solve('3\n7 7 7\n4\n2 7 2 4\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
