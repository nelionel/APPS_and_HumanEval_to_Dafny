import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 4\n1 2\n2 3\n3 1\n4 1\n') == 'no\n'
    assert solve('6 5\n1 2\n2 3\n3 4\n4 5\n3 6\n') == 'yes\n'
    assert solve('2 1\n1 2\n') == 'yes\n'
    assert solve('3 3\n2 1\n1 3\n3 2\n') == 'no\n'
    assert solve('3 2\n1 2\n2 3\n') == 'yes\n'
    assert solve('9 8\n1 2\n2 3\n3 4\n4 1\n5 6\n6 7\n7 8\n8 9\n') == 'no\n'
    assert solve('8 7\n6 2\n1 5\n4 8\n4 7\n6 7\n8 3\n8 1\n') == 'yes\n'
    assert solve('200 5\n93 101\n199 164\n14 94\n115 61\n106 156\n') == 'no\n'
    assert solve('10 9\n6 5\n9 2\n4 7\n2 3\n7 3\n3 4\n10 6\n1 2\n5 8\n') == 'no\n'
    assert solve('10 9\n2 3\n6 8\n10 1\n1 8\n6 7\n8 7\n10 5\n7 10\n2 5\n') == 'no\n'
    assert solve('10 9\n3 2\n4 1\n6 1\n7 1\n9 2\n6 9\n5 2\n7 9\n3 7\n') == 'no\n'
    print('OK')

if __name__ == '__main__':
    main()
