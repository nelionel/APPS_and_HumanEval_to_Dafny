import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10\n3 8 10 1 7 9 6 5 2\n') == '4\n'
    assert solve('5\n4 3 2 1\n') == '5\n'
    assert solve('2\n1\n') == '2\n'
    assert solve('2\n2\n') == '1\n'
    assert solve('3\n1 2\n') == '3\n'
    assert solve('3\n1 3\n') == '2\n'
    assert solve('3\n2 3\n') == '1\n'
    assert solve('3\n2 1\n') == '3\n'
    assert solve('3\n3 1\n') == '2\n'
    assert solve('3\n3 2\n') == '1\n'
    assert solve('5\n2 3 4 5\n') == '1\n'
    assert solve('5\n5 4 3 2\n') == '1\n'
    assert solve('5\n5 2 4 3\n') == '1\n'
    assert solve('5\n1 2 3 4\n') == '5\n'
    assert solve('5\n2 1 3 4\n') == '5\n'
    assert solve('5\n1 5 3 4\n') == '2\n'
    assert solve('5\n1 4 5 2\n') == '3\n'
    assert solve('5\n2 1 5 3\n') == '4\n'
    assert solve('5\n2 3 4 5\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
