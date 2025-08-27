import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2\n4\n6\n8\n10\n') == 'NO\nYES\n2 4 1 5\nNO\nYES\n2 4 6 8 1 3 5 11\nNO\n'
    assert solve('1\n199998\n') == 'NO\n'
    assert solve('3\n2\n4\n6\n') == 'NO\nYES\n2 4 1 5\nNO\n'
    print('OK')

if __name__ == '__main__':
    main()
