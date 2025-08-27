import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('9\n5 1 3 6 8 2 9 0 10\n') == 'YES\n1 0 0 0 0 1 0 1 0 \n'
    assert solve('5\n1 2 4 0 2\n') == 'NO\n'
    assert solve('8\n3 2 0 1 0 1 2 3\n') == 'YES\n1 1 0 1 1 0 0 0 \n'
    assert solve('7\n3 2 0 1 0 1 2\n') == 'YES\n1 1 0 1 1 0 0 \n'
    assert solve('1\n1337\n') == 'YES\n1 \n'
    assert solve('5\n1 4 2 5 3\n') == 'YES\n0 1 0 0 1 \n'
    assert solve('6\n5 1 4 2 6 3\n') == 'YES\n1 0 1 0 0 1 \n'
    assert solve('6\n1 2 100 3 101 4\n') == 'YES\n0 0 1 0 0 1 \n'
    assert solve('12\n12 8 1 3 7 5 9 6 4 10 11 2\n') == 'YES\n1 1 0 0 1 0 0 1 1 0 0 1 \n'
    assert solve('12\n11 2 1 3 5 8 9 10 7 6 4 12\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
