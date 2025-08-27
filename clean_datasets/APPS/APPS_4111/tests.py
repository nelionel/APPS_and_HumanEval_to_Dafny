import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n5 5 4 5 5 5 6\n') == '2\n'
    assert solve('8\n4 8 8 7 8 4 4 5\n') == '2\n'
    assert solve('9\n2 3 4 2 2 3 2 2 4\n') == '3\n'
    assert solve('4\n1 4 3 3\n') == '2\n'
    assert solve('9\n3 4 4 4 4 3 4 4 3\n') == '3\n'
    assert solve('1\n4\n') == '1\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('1\n2\n') == '1\n'
    assert solve('1\n5\n') == '1\n'
    assert solve('1\n179\n') == '1\n'
    assert solve('1\n10\n') == '1\n'
    assert solve('1\n22\n') == '1\n'
    assert solve('1\n9\n') == '1\n'
    assert solve('1\n6575\n') == '1\n'
    assert solve('1\n3\n') == '1\n'
    assert solve('1\n24\n') == '1\n'
    assert solve('105\n5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 4 5 5 5 6\n') == '100\n'
    assert solve('1\n100\n') == '1\n'
    assert solve('1\n789\n') == '1\n'
    assert solve('1\n2308\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
