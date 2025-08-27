import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n4 7 1 5 4 9\n') == '1\n'
    assert solve('5\n1 2 3 4 5\n') == '2\n'
    assert solve('1\n16\n') == '1\n'
    assert solve('4\n1 1 1 1023\n') == '0\n'
    assert solve('10\n2 10 9 1 10 4 7 8 5 4\n') == '5\n'
    assert solve('2\n1 1\n') == '0\n'
    assert solve('2\n1 6\n') == '2\n'
    assert solve('6\n1 7 7 7 7 7\n') == '0\n'
    assert solve('3\n1 2 3\n') == '1\n'
    assert solve('3\n1 3 3\n') == '0\n'
    assert solve('2\n3 3\n') == '2\n'
    assert solve('2\n3 1\n') == '0\n'
    assert solve('3\n1 2 2\n') == '1\n'
    assert solve('2\n2 2\n') == '0\n'
    assert solve('2\n2 1\n') == '2\n'
    assert solve('3\n1 1 3\n') == '0\n'
    assert solve('3\n1 3 2\n') == '1\n'
    assert solve('3\n1 1 2\n') == '1\n'
    assert solve('1\n1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
