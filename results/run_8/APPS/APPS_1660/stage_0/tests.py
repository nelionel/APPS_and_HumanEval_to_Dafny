import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n1 2 1\n2 3 1\n3 1 1\n') == '1\n'
    assert solve('3 3\n1 2 1\n2 3 2\n3 1 3\n') == '3\n'
    assert solve('6 7\n1 2 1\n3 2 5\n2 4 2\n2 5 2\n2 6 9\n5 4 3\n4 3 4\n') == '6\n'
    assert solve('2 2\n1 2 1\n2 1 2\n') == '2\n'
    assert solve('4 3\n1 2 1\n2 3 1\n3 4 2\n') == '2\n'
    assert solve('4 12\n1 2 2\n2 1 2\n1 3 1\n3 1 1\n1 4 1\n4 1 1\n2 3 1\n3 2 1\n2 4 1\n4 2 1\n3 4 2\n4 3 2\n') == '2\n'
    assert solve('3 4\n1 2 1\n2 1 2\n2 3 2\n3 1 3\n') == '3\n'
    assert solve('4 3\n1 2 1\n3 4 1\n2 1 2\n') == '2\n'
    assert solve('5 8\n1 2 1\n2 3 1\n3 4 1\n4 5 1\n1 5 1\n1 3 2\n2 4 2\n3 5 3\n') == '2\n'
    assert solve('3 6\n1 2 1\n2 3 1\n3 1 1\n2 1 2\n3 2 4\n1 3 3\n') == '4\n'
    assert solve('3 3\n1 2 1\n1 3 2\n3 2 3\n') == '2\n'
    assert solve('6 7\n1 2 1\n1 5 1\n5 2 3\n2 3 3\n3 4 4\n1 6 1\n6 2 3\n') == '3\n'
    assert solve('5 5\n1 2 3\n1 3 3\n2 3 4\n3 4 4\n4 5 5\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
