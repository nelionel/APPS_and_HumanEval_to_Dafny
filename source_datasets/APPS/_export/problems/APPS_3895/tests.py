import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 3\n') == '3\n1 2 3\n1 2 3\n'
    assert solve('3\n2 2 2\n') == '1\n1 1 1\n2\n'
    assert solve('2\n2 1\n') == '-1\n'
    assert solve('1\n1\n') == '1\n1\n1\n'
    assert solve('2\n2 1\n') == '-1\n'
    assert solve('2\n2 2\n') == '1\n1 1\n2\n'
    assert solve('5\n5 5 5 3 5\n') == '-1\n'
    assert solve('10\n4 4 4 4 4 4 4 4 4 4\n') == '1\n1 1 1 1 1 1 1 1 1 1\n4\n'
    assert solve('2\n1 2\n') == '2\n1 2\n1 2\n'
    assert solve('3\n3 2 3\n') == '2\n2 1 2\n2 3\n'
    assert solve('3\n1 2 1\n') == '2\n1 2 1\n1 2\n'
    assert solve('4\n4 2 4 4\n') == '2\n2 1 2 2\n2 4\n'
    assert solve('5\n1 4 5 4 5\n') == '3\n1 2 3 2 3\n1 4 5\n'
    assert solve('4\n1 2 1 2\n') == '2\n1 2 1 2\n1 2\n'
    assert solve('5\n1 3 3 4 4\n') == '3\n1 2 2 3 3\n1 3 4\n'
    assert solve('4\n4 2 2 4\n') == '2\n2 1 1 2\n2 4\n'
    assert solve('7\n7 3 3 5 5 7 7\n') == '3\n3 1 1 2 2 3 3\n3 5 7\n'
    assert solve('6\n1 1 1 3 3 3\n') == '-1\n'
    assert solve('4\n2 2 3 2\n') == '2\n1 1 2 1\n2 3\n'
    assert solve('6\n1 2 3 4 5 5\n') == '5\n1 2 3 4 5 5\n1 2 3 4 5\n'
    print('OK')

if __name__ == '__main__':
    main()
