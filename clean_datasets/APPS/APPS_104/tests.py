import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 3 2 1\n') == '2\n'
    assert solve('6\n2 2 2 2 2 2\n') == '3\n'
    assert solve('1\n10000\n') == '1\n'
    assert solve('3\n2 1 1\n') == '1\n'
    assert solve('2\n1 3\n') == '2\n'
    assert solve('4\n2 1 1 3\n') == '3\n'
    assert solve('3\n1 1 3\n') == '3\n'
    assert solve('3\n1 1 1\n') == '2\n'
    assert solve('2\n1 2\n') == '2\n'
    assert solve('3\n2 1 2\n') == '2\n'
    assert solve('5\n1 2 4 3 5\n') == '4\n'
    assert solve('5\n2 2 2 4 3\n') == '4\n'
    assert solve('4\n1 2 3 1\n') == '3\n'
    assert solve('6\n7 3 10 7 3 11\n') == '4\n'
    assert solve('2\n3 4\n') == '2\n'
    assert solve('5\n1 1 1 1 1\n') == '3\n'
    assert solve('4\n1 3 2 3\n') == '3\n'
    assert solve('2\n2 3\n') == '2\n'
    assert solve('3\n32 10 23\n') == '2\n'
    assert solve('7\n1 1 1 1 1 1 1\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
