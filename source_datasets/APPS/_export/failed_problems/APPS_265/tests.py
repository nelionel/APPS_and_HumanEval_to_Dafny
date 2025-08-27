import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4\n2 6 7\n4 2 3 9 5\n3 2 3 9\n100 1 7\n400 3 3 2 5\n100 2 9 2\n500 3 2 9 5\n') == '2 3\n'
    assert solve('4 3\n1 1\n1 2\n1 3\n1 4\n10 4 1 2 3 4\n20 4 1 2 3 4\n30 4 1 2 3 4\n') == '1 2\n'
    assert solve('1 5\n9 9 8 7 6 5 4 3 2 1\n3 4 1 2 3 4\n1 4 5 6 7 8\n4 4 1 3 5 7\n1 4 2 4 6 8\n5 4 1 9 2 8\n') == '2 4\n'
    assert solve('1 2\n8 5 2 7 4 3 6 9 1\n1 3 9 2 3\n1 7 7 8 6 4 9 5 2\n') == '1 2\n'
    assert solve('1 5\n9 9 8 7 6 5 4 3 2 1\n3 4 1 2 3 4\n1 4 5 6 7 8\n4 4 1 3 5 7\n10 4 2 4 6 8\n5 4 1 9 2 8\n') == '1 2\n'
    assert solve('1 2\n8 5 3 9 8 6 7 4 1\n1 7 3 8 2 6 5 7 9\n1 7 3 2 5 6 8 7 4\n') == '1 2\n'
    assert solve('1 2\n2 4 2\n2 1 3\n2 2 3 2\n') == '1 2\n'
    assert solve('1 2\n9 2 8 7 6 3 4 1 5 9\n3 6 4 3 1 7 5 9\n4 2 1 9\n') == '1 2\n'
    assert solve('1 3\n2 8 6\n1 3 6 7 9\n1 3 6 4 3\n1 5 7 4 1 3 8\n') == '1 3\n'
    assert solve('1 3\n5 6 1 9 3 2\n3 6 1 4 5 7 3 9\n1 1 6\n2 1 2\n') == '2 3\n'
    assert solve('1 3\n3 9 4 6\n4 3 6 1 8\n1 6 3 2 4 7 9 1\n2 6 8 6 9 5 1 2\n') == '2 3\n'
    assert solve('1 4\n4 9 7 1 5\n1 8 8 1 9 6 5 7 3 2\n1 2 3 2\n1 3 8 2 1\n1 5 1 4 8 6 7\n') == '1 2\n'
    assert solve('1 4\n3 2 9 1\n1 6 3 1 5 8 9 7\n2 2 2 6\n1 1 7\n3 1 9\n') == '1 2\n'
    assert solve('1 4\n6 5 4 7 1 6 9\n4 5 8 2 9 5 6\n2 8 3 8 1 6 7 5 9 2\n4 4 1 5 7 2\n1 4 8 4 6 2\n') == '2 4\n'
    assert solve('1 5\n6 2 6 3 4 8 9\n1 8 5 3 9 7 6 2 1 4\n1 4 1 3 6 8\n1 2 8 7\n1 1 1\n1 8 1 3 8 2 5 7 9 4\n') == '1 2\n'
    assert solve('1 5\n4 2 5 9 4\n2 1 2\n1 5 2 8 1 9 3\n3 3 1 4 8\n2 5 1 9 7 4 3\n1 2 5 2\n') == '4 5\n'
    assert solve('1 5\n7 1 4 2 6 3 8 9\n2 9 9 7 5 4 6 3 8 2 1\n1 8 8 3 7 9 2 4 6 1\n2 9 1 8 3 5 4 7 2 9 6\n5 3 3 9 2\n2 8 1 8 4 9 2 3 6 5\n') == '1 2\n'
    assert solve('2 2\n8 5 1 4 2 3 8 7 6\n4 6 8 2 9\n1 1 5\n1 5 4 5 8 7 6\n') == '1 2\n'
    assert solve('2 2\n2 3 6\n1 1\n1 5 3 8 9 1 6\n1 3 1 7 8\n') == '1 2\n'
    assert solve('2 2\n9 4 1 3 9 6 5 7 8 2\n8 6 1 4 7 3 5 9 8\n1 2 7 5\n1 5 1 9 4 7 3\n') == '1 2\n'
    print('OK')

if __name__ == '__main__':
    main()
