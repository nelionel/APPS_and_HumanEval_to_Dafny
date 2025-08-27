import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n2 0 3 0 1 1\n') == '5\n1 1\n1 6\n2 3\n2 5\n3 5\n'
    assert solve('1\n0\n') == '0\n'
    assert solve('6\n3 2 2 2 1 1\n') == '-1\n'
    assert solve('3\n3 2 1\n') == '4\n1 1\n1 2\n2 2\n2 3\n'
    assert solve('4\n2 2 1 1\n') == '4\n1 1\n1 4\n2 2\n2 3\n'
    assert solve('4\n3 3 2 1\n') == '6\n1 1\n1 2\n2 2\n2 3\n3 3\n3 4\n'
    assert solve('4\n3 3 3 1\n') == '7\n1 1\n1 2\n2 2\n2 3\n3 3\n3 4\n4 4\n'
    assert solve('4\n1 2 3 1\n') == '-1\n'
    assert solve('4\n1 1 3 1\n') == '5\n1 1\n2 2\n3 3\n3 4\n4 4\n'
    assert solve('4\n1 3 1 1\n') == '5\n1 1\n2 2\n2 3\n3 3\n4 4\n'
    assert solve('4\n2 3 1 1\n') == '5\n1 1\n1 4\n2 2\n2 3\n3 3\n'
    assert solve('1\n2\n') == '-1\n'
    assert solve('1\n3\n') == '-1\n'
    assert solve('1\n1\n') == '1\n1 1\n'
    assert solve('4\n3 2 3 1\n') == '-1\n'
    assert solve('6\n0 0 1 3 2 3\n') == '-1\n'
    assert solve('6\n0 0 2 1 0 3\n') == '-1\n'
    assert solve('6\n0 0 0 2 1 0\n') == '2\n1 4\n1 5\n'
    assert solve('6\n0 1 2 0 3 1\n') == '-1\n'
    assert solve('6\n0 1 3 2 1 2\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
