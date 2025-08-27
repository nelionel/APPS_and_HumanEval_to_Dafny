import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 2 3 4\n1 2 3 6\n5 2 6 27\n3 3 5 18\n') == 'YES\nNO\nNO\nYES\n'
    assert solve('1\n87 63 54 9\n') == 'YES\n'
    assert solve('1\n500 1000 600 131\n') == 'YES\n'
    assert solve('6\n1 1000000000 1 1000000000\n1 1000000000 1 1000000000\n1 1000000000 1 1000000000\n1 1000000000 1 1000000000\n1 1000000000 1 1000000000\n1 1000000000 1 1000000000\n') == 'YES\nYES\nYES\nYES\nYES\nYES\n'
    assert solve('1\n2104 2104 1 2104\n') == 'YES\n'
    assert solve('1\n2104 2104 2104 2104\n') == 'YES\n'
    assert solve('1\n16 2 3 55\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
