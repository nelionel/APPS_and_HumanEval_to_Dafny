import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 2 3 4 3\n1 2 5 4 5\n') == '1 2 5 4 3\n'
    assert solve('5\n4 4 2 3 1\n5 4 5 3 1\n') == '5 4 2 3 1\n'
    assert solve('4\n1 1 3 4\n1 4 3 4\n') == '1 2 3 4\n'
    assert solve('10\n1 2 3 4 7 6 7 8 9 10\n1 2 3 4 5 6 5 8 9 10\n') == '1 2 3 4 5 6 7 8 9 10\n'
    assert solve('10\n1 2 3 4 5 6 7 8 7 10\n1 2 3 4 5 6 7 8 9 9\n') == '1 2 3 4 5 6 7 8 9 10\n'
    assert solve('10\n1 2 3 4 5 6 7 8 4 10\n1 2 3 4 5 6 7 6 9 10\n') == '1 2 3 4 5 6 7 8 9 10\n'
    assert solve('10\n8 6 1 7 9 3 5 2 10 9\n8 6 1 7 4 3 5 2 10 4\n') == '8 6 1 7 4 3 5 2 10 9\n'
    assert solve('10\n2 9 7 7 8 5 4 10 6 1\n2 8 7 3 8 5 4 10 6 1\n') == '2 9 7 3 8 5 4 10 6 1\n'
    assert solve('2\n2 2\n1 1\n') == '1 2\n'
    assert solve('3\n1 2 2\n1 3 3\n') == '1 3 2\n'
    assert solve('3\n2 2 3\n1 2 1\n') == '1 2 3\n'
    assert solve('3\n1 3 3\n1 1 3\n') == '1 2 3\n'
    assert solve('3\n2 1 1\n2 3 3\n') == '2 3 1\n'
    assert solve('3\n3 3 2\n1 1 2\n') == '1 3 2\n'
    assert solve('3\n1 3 3\n3 3 2\n') == '1 3 2\n'
    assert solve('4\n3 2 3 4\n1 2 1 4\n') == '1 2 3 4\n'
    assert solve('4\n2 2 3 4\n1 2 3 2\n') == '1 2 3 4\n'
    assert solve('4\n1 2 4 4\n2 2 3 4\n') == '1 2 3 4\n'
    assert solve('4\n4 1 3 4\n2 1 3 2\n') == '2 1 3 4\n'
    assert solve('4\n3 2 1 3\n4 2 1 2\n') == '4 2 1 3\n'
    print('OK')

if __name__ == '__main__':
    main()
