import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n2 5 3 1\n') == '4\n'
    assert solve('2\n1 5\n') == '0\n'
    assert solve('1\n8\n') == '0\n'
    assert solve('6\n1 1 1 3 2 9\n') == '0\n'
    assert solve('5\n8 9 3 1 9\n') == '0\n'
    assert solve('6\n1 5 2 1 7 11\n') == '0\n'
    assert solve('8\n1 6 11 8 5 10 7 8\n') == '3\n'
    assert solve('3\n4 9 6\n') == '15\n'
    assert solve('2\n4 8\n') == '0\n'
    assert solve('3\n1 1 5\n') == '0\n'
    assert solve('5\n4 5 5 2 11\n') == '0\n'
    assert solve('6\n1 7 2 8 8 2\n') == '10\n'
    assert solve('5\n3 9 3 2 3\n') == '10\n'
    assert solve('7\n6 6 1 1 1 2 3\n') == '5\n'
    assert solve('7\n11 1 2 8 10 5 9\n') == '2\n'
    assert solve('7\n4 5 1 10 10 4 1\n') == '11\n'
    assert solve('10\n5 5 10 10 10 2 4 3 4 10\n') == '0\n'
    assert solve('8\n4 7 11 3 11 3 1 1\n') == '10\n'
    assert solve('2\n5 9\n') == '0\n'
    assert solve('6\n2 1 10 2 7 5\n') == '15\n'
    print('OK')

if __name__ == '__main__':
    main()
