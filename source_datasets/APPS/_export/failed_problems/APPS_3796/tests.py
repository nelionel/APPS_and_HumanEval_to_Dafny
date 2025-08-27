import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('12\n3 1 4 1 5 9 2 6 5 3 5 8\n') == '12\n3 4\n5 1 3 6\n8 5 1 3\n4 9 5 2\n'
    assert solve('5\n1 1 1 1 1\n') == '1\n1 1\n1\n'
    assert solve('1\n1000000000\n') == '1\n1 1\n1000000000\n'
    assert solve('1\n1\n') == '1\n1 1\n1\n'
    assert solve('2\n1 2\n') == '2\n1 2\n1 2\n'
    assert solve('2\n1000000000 1000000000\n') == '1\n1 1\n1000000000\n'
    assert solve('3\n1 2 3\n') == '3\n1 3\n1 2 3\n'
    assert solve('3\n1 2 2\n') == '2\n1 2\n1 2\n'
    assert solve('3\n1 1 1\n') == '1\n1 1\n1\n'
    assert solve('4\n1 2 3 4\n') == '4\n1 4\n1 2 3 4\n'
    assert solve('4\n1 2 3 3\n') == '4\n2 2\n3 1\n2 3\n'
    assert solve('4\n1 1 2 2\n') == '4\n2 2\n1 2\n2 1\n'
    assert solve('4\n1 1 1 4\n') == '2\n1 2\n1 4\n'
    assert solve('5\n5 3 5 6 3\n') == '4\n2 2\n3 5\n5 3\n'
    assert solve('5\n1 2 1 1 1\n') == '2\n1 2\n1 2\n'
    assert solve('5\n1 5 5 4 2\n') == '4\n1 4\n1 2 4 5\n'
    assert solve('6\n3 3 3 3 3 3\n') == '1\n1 1\n3\n'
    assert solve('6\n3 6 7 4 3 5\n') == '6\n2 3\n3 4 6\n7 3 5\n'
    assert solve('6\n7 8 6 8 9 8\n') == '4\n1 4\n6 7 8 9\n'
    assert solve('7\n8 5 10 4 10 8 3\n') == '6\n2 3\n8 10 3\n4 8 10\n'
    print('OK')

if __name__ == '__main__':
    main()
