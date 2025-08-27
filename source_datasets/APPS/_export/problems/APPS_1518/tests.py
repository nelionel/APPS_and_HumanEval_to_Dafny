import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n3 2 1\n') == '1\n1 3\n'
    assert solve('2\n1 2\n') == '0\n'
    assert solve('4\n4 2 3 1\n') == '3\n2 4\n1 2\n2 4\n'
    assert solve('10\n10 9 8 7 6 5 4 3 2 1\n') == '15\n4 10\n2 4\n1 2\n3 9\n2 3\n4 8\n3 4\n5 7\n4 5\n5 6\n6 7\n8 10\n7 8\n8 9\n9 10\n'
    assert solve('1\n1\n') == '0\n'
    assert solve('5\n2 1 4 3 5\n') == '2\n1 2\n3 4\n'
    assert solve('8\n1 3 5 7 8 6 4 2\n') == '6\n2 8\n4 8\n3 4\n5 7\n4 5\n7 8\n'
    assert solve('3\n1 2 3\n') == '0\n'
    assert solve('4\n3 4 1 2\n') == '2\n1 3\n2 4\n'
    assert solve('5\n1 4 2 3 5\n') == '2\n2 3\n3 4\n'
    assert solve('6\n5 3 6 1 4 2\n') == '6\n2 4\n1 2\n2 6\n3 4\n4 5\n5 6\n'
    assert solve('2\n2 1\n') == '1\n1 2\n'
    assert solve('3\n2 1 3\n') == '1\n1 2\n'
    assert solve('3\n1 2 3\n') == '0\n'
    assert solve('3\n1 3 2\n') == '1\n2 3\n'
    assert solve('3\n3 1 2\n') == '2\n1 2\n2 3\n'
    print('OK')

if __name__ == '__main__':
    main()
