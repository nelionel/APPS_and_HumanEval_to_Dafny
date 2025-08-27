import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3\n4 2\n5 7 6\n') == '25\n'
    assert solve('8 8\n1 2 3 4 5 6 7 8\n8 7 6 5 4 3 2 1\n') == '1\n'
    assert solve('1 1\n9\n1\n') == '19\n'
    assert solve('9 1\n5 4 2 3 6 1 7 9 8\n9\n') == '9\n'
    assert solve('5 3\n7 2 5 8 6\n3 1 9\n') == '12\n'
    assert solve('4 5\n5 2 6 4\n8 9 1 3 7\n') == '12\n'
    assert solve('5 9\n4 2 1 6 7\n2 3 4 5 6 7 8 9 1\n') == '1\n'
    assert solve('9 9\n5 4 3 2 1 6 7 8 9\n3 2 1 5 4 7 8 9 6\n') == '1\n'
    assert solve('9 5\n2 3 4 5 6 7 8 9 1\n4 2 1 6 7\n') == '1\n'
    assert solve('9 9\n1 2 3 4 5 6 7 8 9\n1 2 3 4 5 6 7 8 9\n') == '1\n'
    assert solve('9 9\n1 2 3 4 5 6 7 8 9\n9 8 7 6 5 4 3 2 1\n') == '1\n'
    assert solve('9 9\n9 8 7 6 5 4 3 2 1\n1 2 3 4 5 6 7 8 9\n') == '1\n'
    assert solve('9 9\n9 8 7 6 5 4 3 2 1\n9 8 7 6 5 4 3 2 1\n') == '1\n'
    assert solve('1 1\n8\n9\n') == '89\n'
    assert solve('1 1\n9\n8\n') == '89\n'
    assert solve('1 1\n1\n2\n') == '12\n'
    assert solve('1 1\n2\n1\n') == '12\n'
    assert solve('1 1\n9\n9\n') == '9\n'
    assert solve('1 1\n1\n1\n') == '1\n'
    assert solve('4 5\n3 2 4 5\n1 6 5 9 8\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
