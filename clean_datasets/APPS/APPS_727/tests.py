import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n2 5 5 2\n') == '2\n'
    assert solve('5\n6 3 4 1 5\n') == '5\n'
    assert solve('8\n4 4 4 2 2 100 100 100\n') == '3\n'
    assert solve('6\n10 10 50 10 50 50\n') == '4\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('100\n45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45 45\n') == '1\n'
    assert solve('1\n100\n') == '1\n'
    assert solve('2\n1 100\n') == '2\n'
    assert solve('2\n1 1\n') == '1\n'
    assert solve('2\n100 100\n') == '1\n'
    assert solve('3\n1 1 1\n') == '1\n'
    assert solve('3\n1 1 3\n') == '2\n'
    assert solve('3\n1 100 1\n') == '3\n'
    assert solve('3\n1 5 6\n') == '3\n'
    assert solve('3\n10 4 10\n') == '3\n'
    assert solve('3\n10 10 4\n') == '2\n'
    assert solve('4\n100 4 56 33\n') == '4\n'
    assert solve('4\n1 2 2 1\n') == '2\n'
    assert solve('4\n1 1 1 3\n') == '2\n'
    assert solve('4\n5 1 1 1\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
