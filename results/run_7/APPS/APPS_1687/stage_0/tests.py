import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2 2 4\n') == '2\n'
    assert solve('5\n2 1 3 1 6\n') == '1\n'
    assert solve('3\n2 3 5\n') == '-1\n'
    assert solve('1\n331358794\n') == '331358794\n'
    assert solve('5\n506904227 214303304 136194869 838256937 183952885\n') == '-1\n'
    assert solve('2\n500000000 1000000000\n') == '500000000\n'
    assert solve('2\n4 6\n') == '-1\n'
    assert solve('5\n10 8 6 4 2\n') == '2\n'
    assert solve('2\n6 10\n') == '-1\n'
    assert solve('1\n1000000000\n') == '1000000000\n'
    assert solve('2\n6 8\n') == '-1\n'
    assert solve('5\n2 2 2 2 1000000000\n') == '2\n'
    assert solve('2\n6 4\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
