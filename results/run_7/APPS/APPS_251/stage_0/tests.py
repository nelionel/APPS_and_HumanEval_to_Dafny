import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 5\n3 1 2 2 4\n') == '2\n'
    assert solve('4 5\n2 3 4 5\n') == '2\n'
    assert solve('2 2\n1 1\n') == '0\n'
    assert solve('5 5\n5 5 5 5 5\n') == '0\n'
    assert solve('5 20\n5 5 5 5 5\n') == '0\n'
    assert solve('2 3\n2 2\n') == '0\n'
    assert solve('4 5\n2 2 2 2\n') == '0\n'
    assert solve('5 6\n2 2 2 2 7\n') == '1\n'
    assert solve('1 1\n1\n') == '0\n'
    assert solve('5 5\n1 1 1 1 1\n') == '0\n'
    assert solve('3 3\n10 10 10\n') == '0\n'
    assert solve('2 3\n5 5\n') == '0\n'
    assert solve('1 100\n1\n') == '0\n'
    assert solve('1 4\n1\n') == '0\n'
    assert solve('4 4\n4 4 4 4\n') == '0\n'
    assert solve('2 100\n5 5\n') == '0\n'
    assert solve('5 5\n3 3 3 3 3\n') == '0\n'
    assert solve('1 5\n1\n') == '0\n'
    assert solve('1 1\n4\n') == '0\n'
    assert solve('1 5\n5\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
