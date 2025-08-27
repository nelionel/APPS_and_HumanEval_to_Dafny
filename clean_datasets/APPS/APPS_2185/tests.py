import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n6\n3 7 1 4 1 2\n3 7 3 6 3 2\n5\n1 1 1 1 1\n1 2 1 3 1\n2\n42 42\n42 42\n1\n7\n6\n') == 'YES\nNO\nYES\nNO\n'
    assert solve('1\n3\n1 1 1\n1 1 3\n') == 'YES\n'
    assert solve('1\n6\n1 2 2 1 5 6\n1 4 3 4 7 6\n') == 'NO\n'
    assert solve('2\n3\n1 1 2\n1 1 1\n2\n1 1\n1 1\n') == 'NO\nYES\n'
    assert solve('1\n3\n2 5 2\n2 3 2\n') == 'NO\n'
    assert solve('2\n1\n2\n1\n1\n1\n1\n') == 'NO\nYES\n'
    print('OK')

if __name__ == '__main__':
    main()
