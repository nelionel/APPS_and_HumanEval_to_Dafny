import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 3\n6 2\n2 1\n7 3\n') == '4\n'
    assert solve('8 4\n3 1\n6 2\n5 2\n2 1\n') == '-1\n'
    assert solve('8 3\n7 2\n6 2\n1 1\n') == '2\n'
    assert solve('4 2\n8 3\n3 1\n') == '2\n'
    assert solve('11 4\n16 4\n11 3\n10 3\n15 4\n') == '3\n'
    assert solve('16 6\n3 1\n16 4\n10 3\n9 3\n19 5\n8 2\n') == '4\n'
    assert solve('1 0\n') == '1\n'
    assert solve('1 1\n1 1\n') == '1\n'
    assert solve('1 1\n1 1\n') == '1\n'
    assert solve('1 2\n1 1\n2 2\n') == '1\n'
    assert solve('2 2\n2 1\n1 1\n') == '1\n'
    assert solve('2 0\n') == '-1\n'
    assert solve('2 1\n3 3\n') == '2\n'
    assert solve('3 2\n1 1\n3 3\n') == '3\n'
    assert solve('3 3\n1 1\n3 3\n2 2\n') == '3\n'
    assert solve('3 0\n') == '-1\n'
    assert solve('1 1\n2 1\n') == '1\n'
    assert solve('2 2\n2 1\n1 1\n') == '1\n'
    assert solve('2 3\n3 2\n1 1\n2 1\n') == '1\n'
    assert solve('3 0\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
