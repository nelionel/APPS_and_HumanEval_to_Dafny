import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 1\n-1 -1\n2 -1\n') == 'Yes'
    assert solve('4\n1 1\n2 2\n-1 1\n-2 2\n') == 'No'
    assert solve('3\n1 2\n2 1\n4 60\n') == 'Yes'
    assert solve('10\n1 1\n2 2\n3 3\n4 4\n5 5\n6 6\n7 7\n8 8\n9 9\n-1 -1\n') == 'Yes'
    assert solve('2\n1000000000 -1000000000\n1000000000 1000000000\n') == 'Yes'
    assert solve('23\n-1 1\n-1 2\n-2 4\n-7 -8\n-3 3\n-9 -14\n-5 3\n-6 2\n-7 11\n-4 4\n-8 5\n1 1\n-1 -1\n-1 -2\n-2 -4\n-7 8\n-3 -3\n-9 14\n-5 -3\n-6 -2\n-7 -11\n-4 -4\n-8 -5\n') == 'Yes'
    assert solve('4\n-1000000000 -1000000000\n1000000000 1000000000\n-1000000000 1000000000\n1000000000 -1000000000\n') == 'No'
    assert solve('2\n-1000000000 1000000000\n-1000000000 -1000000000\n') == 'Yes'
    assert solve('5\n-1 -1\n-2 2\n2 2\n2 -2\n3 2\n') == 'No'
    assert solve('2\n1 0\n-1 0\n') == 'Yes'
    assert solve('4\n-1 1\n-1 2\n-1 3\n-1 4\n') == 'Yes'
    assert solve('2\n-1 0\n1 0\n') == 'Yes'
    assert solve('2\n1 2\n-1 2\n') == 'Yes'
    assert solve('2\n8 0\n7 0\n') == 'Yes'
    assert solve('6\n-1 0\n-2 0\n-1 -1\n-1 5\n1 0\n1 1\n') == 'No'
    assert solve('4\n1 0\n2 0\n-1 0\n-2 0\n') == 'No'
    assert solve('4\n-2 0\n-1 0\n1 0\n2 0\n') == 'No'
    assert solve('2\n1 1\n-1 1\n') == 'Yes'
    assert solve('4\n-1 0\n-2 0\n1 0\n2 0\n') == 'No'
    assert solve('2\n4 3\n-4 -2\n') == 'Yes'
    print('OK')

if __name__ == '__main__':
    main()
