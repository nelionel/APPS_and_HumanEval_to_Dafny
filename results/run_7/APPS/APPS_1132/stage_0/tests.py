import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n1 2\n2 3\n3 4\n') == 'bus topology\n'
    assert solve('4 4\n1 2\n2 3\n3 4\n4 1\n') == 'ring topology\n'
    assert solve('4 3\n1 2\n1 3\n1 4\n') == 'star topology\n'
    assert solve('4 4\n1 2\n2 3\n3 1\n1 4\n') == 'unknown topology\n'
    assert solve('5 4\n1 2\n3 5\n1 4\n5 4\n') == 'bus topology\n'
    assert solve('5 5\n3 4\n5 2\n2 1\n5 4\n3 1\n') == 'ring topology\n'
    assert solve('5 4\n4 2\n5 2\n1 2\n2 3\n') == 'star topology\n'
    assert solve('5 9\n5 3\n4 5\n3 1\n3 2\n2 1\n2 5\n1 5\n1 4\n4 2\n') == 'unknown topology\n'
    assert solve('4 3\n2 4\n1 3\n4 1\n') == 'bus topology\n'
    assert solve('4 4\n2 4\n4 1\n1 3\n2 3\n') == 'ring topology\n'
    assert solve('4 3\n1 2\n2 4\n3 2\n') == 'star topology\n'
    assert solve('4 4\n3 2\n2 4\n4 1\n1 2\n') == 'unknown topology\n'
    assert solve('10 9\n10 6\n3 4\n8 9\n8 4\n6 1\n2 9\n5 1\n7 5\n10 3\n') == 'bus topology\n'
    assert solve('10 10\n1 4\n3 6\n10 7\n5 8\n2 10\n3 4\n7 5\n9 6\n8 1\n2 9\n') == 'ring topology\n'
    assert solve('10 9\n1 4\n4 10\n4 9\n8 4\n4 7\n4 5\n4 2\n4 6\n4 3\n') == 'star topology\n'
    assert solve('10 14\n3 2\n7 2\n6 4\n8 1\n3 9\n5 6\n6 3\n4 1\n2 5\n7 10\n9 5\n7 1\n8 10\n3 4\n') == 'unknown topology\n'
    assert solve('4 4\n1 2\n2 3\n2 4\n3 4\n') == 'unknown topology\n'
    assert solve('5 4\n1 2\n1 3\n1 4\n4 5\n') == 'unknown topology\n'
    assert solve('10 9\n10 1\n10 2\n10 3\n10 4\n10 5\n10 6\n10 7\n10 8\n10 9\n') == 'star topology\n'
    assert solve('6 6\n1 2\n2 3\n3 1\n4 5\n5 6\n6 1\n') == 'unknown topology\n'
    print('OK')

if __name__ == '__main__':
    main()
