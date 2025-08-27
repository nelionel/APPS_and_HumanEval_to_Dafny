import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\n1 2 2 3\n') == 'YES\n1 2 1 2 \n'
    assert solve('5 2\n3 2 1 2 3\n') == 'YES\n2 2 1 1 1 \n'
    assert solve('5 2\n2 1 1 2 1\n') == 'NO\n'
    assert solve('5 4\n1 1 1 2 2\n') == 'YES\n1 2 3 4 1 \n'
    assert solve('11 9\n1 1 2 2 2 2 2 2 3 4 5\n') == 'YES\n1 2 3 4 5 6 7 8 9 1 2 \n'
    assert solve('4 4\n1 2 2 3\n') == 'YES\n1 2 3 4 \n'
    assert solve('5 5\n1 1 2 1 1\n') == 'YES\n1 2 5 3 4 \n'
    assert solve('4 4\n1 1 2 2\n') == 'YES\n1 2 3 4 \n'
    assert solve('5 4\n1 2 1 2 3\n') == 'YES\n1 3 2 4 1 \n'
    assert solve('5 5\n1 1 2 1 3\n') == 'YES\n1 2 4 3 5 \n'
    assert solve('10 10\n1 2 3 1 2 3 4 5 6 7\n') == 'YES\n1 3 5 2 4 6 7 8 9 10 \n'
    assert solve('8 6\n1 2 3 3 2 2 3 1\n') == 'YES\n1 3 6 1 4 5 2 2 \n'
    assert solve('6 4\n1 1 2 2 3 3\n') == 'YES\n1 2 3 4 1 2 \n'
    assert solve('5 5\n1 1 2 2 3\n') == 'YES\n1 2 3 4 5 \n'
    assert solve('4 3\n2 2 1 1\n') == 'YES\n3 1 1 2 \n'
    assert solve('10 10\n1 1 2 2 3 3 4 4 5 5\n') == 'YES\n1 2 3 4 5 6 7 8 9 10 \n'
    assert solve('6 5\n1 1 2 2 3 3\n') == 'YES\n1 2 3 4 5 1 \n'
    assert solve('4 4\n3 3 3 5\n') == 'YES\n1 2 3 4 \n'
    assert solve('9 8\n1 2 2 3 3 3 4 5 4\n') == 'YES\n1 2 3 4 5 6 7 1 8 \n'
    assert solve('5 5\n2 1 1 2 1\n') == 'YES\n4 1 2 5 3 \n'
    print('OK')

if __name__ == '__main__':
    main()
