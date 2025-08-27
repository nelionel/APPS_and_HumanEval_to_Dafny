import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n0 0 1\n2 0 1\n4 0 1\n') == '4\n'
    assert solve('3\n0 0 2\n3 0 2\n6 0 2\n') == '6\n'
    assert solve('3\n0 0 2\n2 0 2\n1 1 2\n') == '8\n'
    assert solve('1\n0 0 10\n') == '2\n'
    assert solve('2\n-10 10 1\n10 -10 1\n') == '3\n'
    assert solve('2\n-6 6 9\n3 -6 6\n') == '3\n'
    assert solve('2\n-10 -10 10\n10 10 10\n') == '3\n'
    assert solve('3\n-4 1 5\n-7 7 10\n-3 -4 8\n') == '8\n'
    assert solve('3\n-2 8 10\n3 -2 5\n3 1 3\n') == '8\n'
    assert solve('3\n0 0 2\n0 0 4\n3 0 2\n') == '6\n'
    assert solve('3\n8 5 7\n7 3 7\n5 2 5\n') == '8\n'
    assert solve('3\n-6 5 7\n1 -2 7\n7 9 7\n') == '8\n'
    assert solve('3\n1 -7 10\n-7 9 10\n-2 -1 4\n') == '8\n'
    assert solve('3\n-2 -3 5\n-6 1 7\n5 4 5\n') == '7\n'
    assert solve('3\n3 -2 7\n-1 2 5\n-4 1 3\n') == '7\n'
    assert solve('3\n4 5 10\n1 -1 5\n-1 -5 5\n') == '6\n'
    assert solve('3\n-1 0 5\n-2 1 5\n-5 4 7\n') == '6\n'
    assert solve('3\n-3 3 5\n1 -1 7\n2 5 10\n') == '7\n'
    assert solve('3\n-4 4 3\n5 6 4\n1 -5 9\n') == '6\n'
    assert solve('3\n-4 4 4\n2 4 2\n-1 0 6\n') == '7\n'
    print('OK')

if __name__ == '__main__':
    main()
