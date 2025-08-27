import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 5\n3 3\n4 5\n') == '4\n'
    assert solve('4 6\n5 8\n3 6\n2 3\n2 2\n') == '3\n'
    assert solve('1 5\n1 7\n') == '-1\n'
    assert solve('4 9\n10 13\n4 18\n13 3\n10 6\n') == '13\n'
    assert solve('1 1\n1 1000000000\n') == '-999999998\n'
    assert solve('1 1\n1000000000 1000000000\n') == '1\n'
    assert solve('1 1\n1000000000 1\n') == '1000000000\n'
    assert solve('2 3\n1000000000 1\n2 2\n') == '1000000000\n'
    assert solve('2 5\n1 7\n1 1000000000\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
