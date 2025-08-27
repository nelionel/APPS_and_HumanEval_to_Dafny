import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n2 3\n1 1\n3 6\n6 8\n1 2\n4 1\n31235 6578234\n') == 'YES\nYES\nNO\nYES\nNO\nYES\nYES\n'
    assert solve('1\n2 3\n') == 'YES\n'
    assert solve('1\n5 1000000000\n') == 'YES\n'
    assert solve('1\n4 1000000000\n') == 'YES\n'
    assert solve('1\n98989876 98989877\n') == 'YES\n'
    assert solve('1\n858993461 1000000000\n') == 'YES\n'
    assert solve('1\n1000 23222\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
