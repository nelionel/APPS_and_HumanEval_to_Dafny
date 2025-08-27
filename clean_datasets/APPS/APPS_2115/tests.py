import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n5 2 1 1 2 2\n') == '2\n5 4 '
    assert solve('4\n1000000000 1000000000 1000000000 1000000000\n') == '1\n1000000002 '
    assert solve('7\n4 10 22 11 12 5 6\n') == '7\n4 10 22 11 12 5 6 '
    assert solve('2\n1 1\n') == '1\n2 '
    assert solve('3\n2 1 1\n') == '1\n3 '
    assert solve('4\n3 2 1 1\n') == '1\n4 '
    assert solve('7\n5 5 4 4 5 6 7\n') == '3\n7 6 7 '
    print('OK')

if __name__ == '__main__':
    main()
