import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 2\n1 3\n2 4\n1 2 3 4\n') == 'Yes'
    assert solve('4\n1 2\n1 3\n2 4\n1 2 4 3\n') == 'No'
    assert solve('6\n1 2\n1 5\n2 3\n2 4\n5 6\n1 2 5 3 4 6\n') == 'Yes'
    assert solve('6\n1 2\n1 5\n2 3\n2 4\n5 6\n1 5 2 3 4 6\n') == 'No'
    assert solve('6\n1 2\n1 5\n2 3\n2 4\n5 6\n1 2 5 3 6 4\n') == 'No'
    assert solve('7\n1 2\n1 5\n2 3\n2 4\n5 6\n5 7\n1 2 5 6 7 3 4\n') == 'No'
    assert solve('7\n1 2\n1 5\n2 3\n2 4\n5 6\n5 7\n1 5 2 6 7 3 4\n') == 'Yes'
    assert solve('7\n1 2\n1 5\n2 3\n2 4\n5 6\n6 7\n1 2 5 6 3 4 7\n') == 'No'
    assert solve('7\n1 2\n1 5\n2 3\n2 4\n5 6\n6 7\n1 2 5 3 4 7 6\n') == 'No'
    assert solve('1\n1\n') == 'Yes'
    assert solve('2\n1 2\n2 1\n') == 'No'
    assert solve('2\n2 1\n1 2\n') == 'Yes'
    assert solve('10\n1 2\n2 3\n3 4\n4 5\n5 6\n6 7\n7 8\n8 9\n9 10\n1 2 3 4 5 6 7 8 9 10\n') == 'Yes'
    assert solve('11\n1 2\n2 8\n3 7\n4 9\n5 10\n5 11\n6 4\n6 5\n7 1\n1 6\n1 6 7 2 5 4 3 8 11 10 9\n') == 'Yes'
    assert solve('11\n1 2\n2 8\n3 7\n4 9\n5 10\n5 11\n6 4\n6 5\n1 7\n6 1\n1 6 7 2 5 4 3 8 9 10 11\n') == 'No'
    assert solve('8\n1 2\n1 6\n1 7\n8 2\n5 6\n6 4\n3 7\n1 6 7 2 5 4 8 3\n') == 'No'
    assert solve('8\n1 2\n1 6\n1 7\n8 2\n5 6\n6 4\n3 7\n1 6 7 2 5 4 3 8\n') == 'Yes'
    assert solve('3\n1 2\n1 3\n2 1 3\n') == 'No'
    assert solve('2\n2 1\n2 1\n') == 'No'
    assert solve('4\n2 3\n3 1\n4 1\n2 3 1 4\n') == 'No'
    print('OK')

if __name__ == '__main__':
    main()
