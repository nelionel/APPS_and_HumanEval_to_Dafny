import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n-1 -1 1\n') == '2\n'
    assert solve('8\n1 -1 1 -1 -1 1 1 1\n') == '1\n'
    assert solve('11\n-1 -1 2 -1 -1 -1 -1 -1 -1 -1 -1\n') == '8\n'
    assert solve('7\n-1 -1 1 1 -1 -1 1\n') == '2\n'
    assert solve('21\n-1 -1 -1 -1 -1 3 2 -1 6 -1 -1 2 1 -1 2 2 1 6 5 -1 5\n') == '5\n'
    assert solve('98\n-1 -1 1 -1 -1 -1 -1 1 -1 -1 1 -1 -1 1 -1 1 1 1 -1 1 1 1 1 1 -1 1 -1 -1 -1 -1 1 -1 -1 1 1 -1 1 1 1 -1 -1 -1 -1 -1 -1 1 -1 -1 -1 1 -1 1 -1 1 -1 1 1 1 1 1 1 1 -1 -1 1 1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 1 -1 1 1 1 -1 1 1 -1 -1 -1 1 1 1 -1 -1 -1 1 -1 1 1\n') == '13\n'
    assert solve('3\n-1 5 4\n') == '1\n'
    assert solve('146\n4 -1 -1 -1 -1 -1 -1 -1 -1 -1 4 -1 3 -1 3 -1 -1 1 4 -1 2 -1 -1 3 -1 -1 -1 4 1 -1 -1 -1 4 -1 -1 -1 -1 -1 -1 3 2 -1 3 2 4 5 2 4 1 5 -1 -1 2 -1 -1 1 -1 5 3 -1 1 2 2 3 5 3 -1 -1 3 -1 -1 3 5 5 -1 -1 5 -1 4 4 1 -1 -1 -1 2 1 -1 -1 -1 2 5 3 -1 -1 -1 3 -1 5 4 -1 1 -1 -1 3 -1 -1 3 1 1 2 -1 -1 -1 1 3 1 -1 2 -1 -1 5 5 -1 -1 3 4 5 1 -1 2 -1 -1 -1 3 -1 5 3 2 -1 2 -1 -1 5 -1 3 -1\n') == '5\n'
    assert solve('1\n2\n') == '0\n'
    assert solve('1\n-1\n') == '1\n'
    assert solve('2\n1 -1\n') == '0\n'
    assert solve('2\n-1 1\n') == '1\n'
    assert solve('2\n1 1\n') == '0\n'
    assert solve('2\n-1 -1\n') == '2\n'
    assert solve('4\n10 -1 -1 -1\n') == '0\n'
    assert solve('1\n1\n') == '0\n'
    assert solve('4\n-1 -1 1 1\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
