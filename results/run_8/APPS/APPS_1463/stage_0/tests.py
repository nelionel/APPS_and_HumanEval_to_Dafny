import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 1 2\n2 3 1\n6 4 1\n') == 'Yes\n'
    assert solve('3\n1 5 2\n1 1 1\n1 2 3\n') == 'No\n'
    assert solve('1\n1\n') == 'Yes\n'
    assert solve('4\n1 1 1 1\n1 11 1 2\n2 5 1 4\n3 9 4 1\n') == 'Yes\n'
    assert solve('4\n1 1 1 1\n1 7 1 1\n1 3 1 2\n2 6 3 1\n') == 'Yes\n'
    assert solve('4\n1 1 1 1\n1 12 1 2\n4 4 1 3\n5 10 6 1\n') == 'Yes\n'
    assert solve('4\n1 1 1 1\n1 13 1 2\n4 5 1 3\n5 11 6 1\n') == 'Yes\n'
    assert solve('4\n1 1 1 1\n1 13 1 2\n4 5 1 3\n7 11 6 1\n') == 'No\n'
    assert solve('4\n1 1 1 1\n1 14 1 6\n4 5 1 5\n3 8 2 1\n') == 'Yes\n'
    assert solve('10\n3 2 6 5 1 2 1 1 2 1\n1 2 2 3 1 4 1 1 1 1\n1 1 3 1 2 2 2 1 1 1\n1 3 1 2 1 2 1 1 1 1\n12 1 4 3 3 1 1 1 2 1\n8 1 1 1 1 3 6 5 1 3\n1 1 1 2 4 1 3 2 1 1\n1 1 1 1 1 1 1 2 1 1\n1 2 1 1 1 1 1 1 1 1\n2 1 1 1 1 1 1 1 1 2\n') == 'Yes\n'
    assert solve('4\n1 2 3 5\n1 1 1 1\n1 1 1 1\n1 1 1 1\n') == 'No\n'
    assert solve('1\n2\n') == 'No\n'
    assert solve('3\n1 1 4\n1 1 2\n1 1 2\n') == 'No\n'
    assert solve('1\n5\n') == 'No\n'
    assert solve('3\n1 2 1\n2 2 3\n1 3 1\n') == 'No\n'
    assert solve('3\n2 1 1\n2 1 1\n2 1 1\n') == 'No\n'
    assert solve('1\n60000\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
