import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5\n1 5 3\n') == '2\n'
    assert solve('1 2\n1\n') == '1\n'
    assert solve('1 1\n1\n') == '0\n'
    assert solve('1 1\n2\n') == '0\n'
    assert solve('2 2\n2 3\n') == '0\n'
    assert solve('2 3\n2 1\n') == '1\n'
    assert solve('3 3\n2 3 2\n') == '1\n'
    assert solve('3 2\n2 3 4\n') == '0\n'
    assert solve('3 4\n2 1 2\n') == '2\n'
    assert solve('4 4\n2 1 2 3\n') == '2\n'
    assert solve('4 3\n2 1 2 3\n') == '1\n'
    assert solve('4 6\n2 3 4 5\n') == '4\n'
    assert solve('5 5\n2 1 2 3 4\n') == '3\n'
    assert solve('5 3\n2 3 2 1 2\n') == '1\n'
    assert solve('5 7\n2 1 2 3 4\n') == '5\n'
    assert solve('6 6\n2 3 2 3 4 3\n') == '4\n'
    assert solve('6 4\n2 3 2 3 4 3\n') == '2\n'
    assert solve('6 9\n2 1 2 1 2 3\n') == '6\n'
    assert solve('7 7\n2 3 4 5 6 5 6\n') == '5\n'
    assert solve('7 4\n2 1 2 3 2 3 2\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
