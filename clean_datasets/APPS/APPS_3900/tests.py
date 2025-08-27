import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\n2 3\n1 4\n1 4\n2 1\n') == '6\n'
    assert solve('8 6\n5 6\n5 7\n5 8\n6 2\n2 1\n7 3\n1 3\n1 4\n') == '1\n'
    assert solve('3 2\n2 3\n3 1\n2 1\n') == '3\n'
    assert solve('4 1\n3 2\n4 1\n4 2\n1 2\n') == '6\n'
    assert solve('4 2\n3 4\n4 3\n4 2\n3 1\n') == '6\n'
    assert solve('4 3\n3 2\n4 3\n2 4\n3 2\n') == '5\n'
    assert solve('4 4\n2 3\n3 4\n2 4\n2 1\n') == '2\n'
    assert solve('5 1\n4 2\n4 5\n5 1\n5 1\n4 2\n') == '10\n'
    assert solve('5 2\n4 3\n1 3\n4 2\n1 2\n1 4\n') == '10\n'
    assert solve('5 3\n5 3\n5 1\n2 1\n5 3\n1 4\n') == '9\n'
    assert solve('5 5\n3 2\n3 4\n2 5\n3 2\n4 3\n') == '3\n'
    assert solve('10 1\n4 9\n8 9\n7 6\n1 5\n3 6\n4 3\n4 6\n10 1\n1 8\n7 9\n') == '45\n'
    assert solve('10 2\n10 2\n9 3\n9 4\n7 2\n4 6\n10 1\n9 2\n3 10\n7 1\n5 1\n') == '43\n'
    assert solve('10 3\n6 3\n6 10\n2 5\n5 7\n6 2\n9 2\n8 1\n10 5\n5 10\n7 6\n') == '34\n'
    assert solve('10 4\n8 7\n1 5\n7 4\n7 8\n3 2\n10 8\n3 6\n9 7\n8 7\n4 1\n') == '19\n'
    assert solve('8 8\n6 5\n1 6\n1 6\n1 6\n1 6\n1 2\n1 3\n6 4\n') == '1\n'
    assert solve('5 5\n3 2\n3 4\n1 2\n1 2\n1 2\n') == '3\n'
    assert solve('8 7\n7 8\n7 8\n1 6\n1 6\n1 2\n1 3\n6 4\n6 5\n') == '0\n'
    assert solve('6 5\n5 6\n5 6\n5 6\n5 6\n1 2\n3 4\n') == '8\n'
    assert solve('10 10\n5 6\n1 4\n1 4\n1 2\n1 2\n1 2\n1 3\n1 3\n1 3\n1 4\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
