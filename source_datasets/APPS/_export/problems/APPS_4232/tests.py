import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 4\n3 7 5 1 10 3 20\n') == '5\n'
    assert solve('7 2\n3 7 5 1 10 3 20\n') == '-1\n'
    assert solve('1 0\n1\n') == '-1\n'
    assert solve('1 0\n2\n') == '1\n'
    assert solve('1 1\n1000000000\n') == '1000000000\n'
    assert solve('3 0\n3 3 3\n') == '2\n'
    assert solve('3 0\n2 2 3\n') == '1\n'
    assert solve('5 0\n3 4 5 6 7\n') == '2\n'
    assert solve('4 0\n2 3 4 5\n') == '1\n'
    assert solve('2 2\n1000000000 1000000000\n') == '1000000000\n'
    assert solve('7 2\n2 7 5 1 10 2 20\n') == '-1\n'
    assert solve('2 1\n1 1\n') == '-1\n'
    assert solve('5 3\n1 3 3 4 5\n') == '3\n'
    assert solve('4 4\n1000000000 1000000000 1000000000 1000000000\n') == '1000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
