import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 4\n1 4 5 60 4\n') == '8\n'
    assert solve('3 1\n1 1 1\n') == '6\n'
    assert solve('15 2\n1 2 3 1 2 3 1 2 3 1 2 3 1 2 3\n') == '97\n'
    assert solve('1 1\n1\n') == '1\n'
    assert solve('2 1\n1 2\n') == '2\n'
    assert solve('2 1\n2 1\n') == '2\n'
    assert solve('2 2\n1 2\n') == '1\n'
    assert solve('2 2\n2 1\n') == '1\n'
    assert solve('3 1\n1 2 3\n') == '2\n'
    assert solve('3 1\n1 3 2\n') == '2\n'
    assert solve('3 1\n2 1 3\n') == '3\n'
    assert solve('3 1\n2 3 1\n') == '2\n'
    assert solve('3 1\n3 1 2\n') == '3\n'
    assert solve('3 1\n3 2 1\n') == '2\n'
    assert solve('2 2\n1 1\n') == '0\n'
    assert solve('3 2\n1 1 2\n') == '1\n'
    assert solve('2 1\n1 1\n') == '3\n'
    assert solve('1 1\n2\n') == '0\n'
    assert solve('2 2\n4 1\n') == '0\n'
    assert solve('3 3\n5 5 3\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
