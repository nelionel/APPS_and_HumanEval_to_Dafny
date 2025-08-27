import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 3 3 3 6\n') == '5\n'
    assert solve('2\n2 1\n') == '3\n'
    assert solve('1\n1\n') == '2\n'
    assert solve('1\n1000000000\n') == '2\n'
    assert solve('1\n2\n') == '2\n'
    assert solve('2\n1 1\n') == '2\n'
    assert solve('2\n1 3\n') == '3\n'
    assert solve('2\n2 2\n') == '3\n'
    assert solve('2\n2 3\n') == '3\n'
    assert solve('2\n3 3\n') == '3\n'
    assert solve('3\n1 1 1\n') == '2\n'
    assert solve('3\n2 1 1\n') == '3\n'
    assert solve('3\n3 1 1\n') == '3\n'
    assert solve('3\n1 1 4\n') == '3\n'
    assert solve('3\n2 1 2\n') == '3\n'
    assert solve('3\n3 2 1\n') == '4\n'
    assert solve('3\n2 4 1\n') == '4\n'
    assert solve('3\n3 3 1\n') == '4\n'
    assert solve('3\n1 3 4\n') == '4\n'
    assert solve('3\n4 1 4\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
