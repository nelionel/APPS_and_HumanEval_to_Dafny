import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 9\n9 9 9 9 9 9\n') == '6\n'
    assert solve('3 2\n6 2 6\n') == '2\n'
    assert solve('2 1\n1 2\n') == '2\n'
    assert solve('1 1\n500000\n') == '1\n'
    assert solve('1 500000\n500000\n') == '1\n'
    assert solve('9 2\n1 2 1 2 1 2 1 3 3\n') == '5\n'
    assert solve('29 3\n1 4 3 4 3 3 4 1 1 3 4 1 3 3 4 1 3 1 2 3 1 4 2 2 3 4 2 4 2\n') == '12\n'
    assert solve('18 1\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '18\n'
    assert solve('18 1\n2 2 2 2 1 1 1 1 2 1 2 2 1 2 2 2 2 2\n') == '12\n'
    assert solve('18 2\n3 3 2 2 3 2 1 2 2 1 3 1 1 3 3 3 3 2\n') == '11\n'
    assert solve('18 1\n3 3 1 3 1 1 3 4 2 2 2 1 2 1 4 1 4 3\n') == '9\n'
    assert solve('18 2\n5 3 4 2 3 4 3 4 1 5 4 1 3 3 2 3 4 1\n') == '6\n'
    assert solve('18 5\n4 4 4 6 6 4 1 1 1 1 3 3 4 5 6 4 1 3\n') == '6\n'
    assert solve('18 3\n7 3 5 7 5 4 4 1 2 6 5 5 6 6 6 3 1 1\n') == '6\n'
    assert solve('18 1\n8 2 3 1 8 3 3 2 7 5 8 2 7 1 4 3 1 3\n') == '5\n'
    assert solve('18 1\n5 4 7 9 2 5 1 2 5 8 8 3 8 4 4 6 3 7\n') == '4\n'
    assert solve('18 4\n2 4 9 5 8 3 8 9 5 5 8 1 1 6 6 5 9 8\n') == '5\n'
    assert solve('39 1\n4 2 1 1 3 5 1 5 1 1 3 3 4 3 1 1 4 5 1 5 2 3 3 1 5 1 2 1 1 4 1 1 5 2 2 1 1 2 4\n') == '19\n'
    assert solve('11 4\n1 4 3 4 3 3 4 1 1 3 4\n') == '6\n'
    assert solve('13 4\n1 4 3 4 3 3 4 1 1 3 4 3 4\n') == '7\n'
    print('OK')

if __name__ == '__main__':
    main()
