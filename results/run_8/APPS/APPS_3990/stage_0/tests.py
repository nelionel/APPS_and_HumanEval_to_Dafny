import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\n1 3\n3 4\n') == '2\n'
    assert solve('4 6\n1 2\n1 3\n1 4\n2 3\n2 4\n3 4\n') == '-1\n'
    assert solve('5 5\n4 2\n3 5\n4 5\n5 1\n1 2\n') == '3\n'
    assert solve('5 4\n1 2\n3 2\n3 4\n5 4\n') == '4\n'
    assert solve('3 1\n1 2\n') == '-1\n'
    assert solve('2 1\n1 2\n') == '-1\n'
    assert solve('2 0\n') == '-1\n'
    assert solve('20 0\n') == '-1\n'
    assert solve('381 0\n') == '-1\n'
    assert solve('3 3\n1 2\n2 3\n3 1\n') == '-1\n'
    assert solve('3 0\n') == '-1\n'
    assert solve('3 1\n1 3\n') == '2\n'
    assert solve('3 2\n2 3\n3 1\n') == '-1\n'
    assert solve('4 1\n1 4\n') == '2\n'
    assert solve('4 5\n1 3\n2 1\n3 4\n4 2\n2 3\n') == '2\n'
    assert solve('20 1\n20 1\n') == '2\n'
    assert solve('21 1\n21 1\n') == '2\n'
    assert solve('100 1\n100 1\n') == '2\n'
    assert solve('400 1\n1 400\n') == '2\n'
    assert solve('5 5\n2 5\n1 2\n1 4\n1 3\n3 2\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
