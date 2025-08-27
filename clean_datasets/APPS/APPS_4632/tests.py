import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n5\n1 3\n1 2\n3 3\n5 5\n4 3\n2\n1 0\n0 1\n1\n4 3\n') == 'YES\nRUUURRRRUU\nNO\nYES\nRRRRUUU\n'
    assert solve('2\n1\n1 1\n1\n1 1\n') == 'YES\nRU\nYES\nRU\n'
    print('OK')

if __name__ == '__main__':
    main()
