import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n2 1 3\n2 4 2\n') == '6 2'
    assert solve('3\n1 2\n2 1 3\n') == '-1'
    assert solve('5\n4 5 3 2 4\n1 1\n') == '1 1'
    assert solve('6\n2 6 5\n4 1 2 3 4\n') == '6 1'
    assert solve('7\n6 6 5 2 7 4 1\n1 3\n') == '1 1'
    assert solve('8\n7 2 3 1 5 6 4 8\n1 7\n') == '15 1'
    assert solve('9\n2 3 6\n7 9 7 8 5 2 1 4\n') == '2 2'
    assert solve('10\n3 7 10 8\n7 4 6 9 2 5 1 3\n') == '25 1'
    assert solve('3\n2 2 1\n1 3\n') == '2 2'
    assert solve('3\n2 3 2\n1 1\n') == '1 1'
    assert solve('3\n1 3\n2 2 1\n') == '2 1'
    assert solve('3\n1 1\n2 3 2\n') == '1 2'
    assert solve('3\n1 2\n2 3 1\n') == '1 2'
    assert solve('3\n2 3 1\n1 2\n') == '1 1'
    assert solve('3\n1 3\n2 1 2\n') == '-1'
    assert solve('3\n2 1 3\n1 2\n') == '-1'
    assert solve('3\n2 1 2\n1 3\n') == '-1'
    assert solve('2\n1 1\n1 2\n') == '1 2'
    assert solve('4\n2 2 1\n2 4 3\n') == '2 2'
    assert solve('4\n1 2\n3 3 4 1\n') == '1 2'
    print('OK')

if __name__ == '__main__':
    main()
