import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1\n3 4\n') == 'Kevin\n'
    assert solve('1 2\n3\n') == 'Nicky\n'
    assert solve('4 5\n20 21 22 25\n') == 'Kevin\n'
    assert solve('5 1\n1 7 7 6 6\n') == 'Kevin\n'
    assert solve('7 1\n8 6 10 10 1 5 8\n') == 'Kevin\n'
    assert solve('10 1\n2 3 5 2 7 4 7 7 4 2\n') == 'Kevin\n'
    assert solve('10 1\n5 6 3 10 6 6 1 1 5 3\n') == 'Kevin\n'
    assert solve('6 1\n1 4 4 4 2 2\n') == 'Kevin\n'
    assert solve('10 2\n3 10 10 8 6 10 9 9 5 7\n') == 'Kevin\n'
    assert solve('6 2\n5 3 5 6 2 2\n') == 'Kevin\n'
    assert solve('9 2\n8 2 9 4 7 5 2 4 9\n') == 'Kevin\n'
    assert solve('9 2\n2 8 4 2 5 7 1 8 10\n') == 'Kevin\n'
    assert solve('7 2\n9 1 7 6 10 3 5\n') == 'Kevin\n'
    assert solve('2 2\n1 2\n') == 'Kevin\n'
    assert solve('2 2\n2 2\n') == 'Nicky\n'
    assert solve('4 100\n2 1 2 2\n') == 'Kevin\n'
    assert solve('2 2\n2 3\n') == 'Kevin\n'
    assert solve('2 2\n2 4\n') == 'Kevin\n'
    assert solve('2 2\n2 5\n') == 'Kevin\n'
    assert solve('2 2\n2 6\n') == 'Kevin\n'
    print('OK')

if __name__ == '__main__':
    main()
