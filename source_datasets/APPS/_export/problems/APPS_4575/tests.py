import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n7 1\n2\n5\n10\n') == '8\n'
    assert solve('2\n8 20\n1\n10\n') == '29\n'
    assert solve('5\n30 44\n26\n18\n81\n18\n6\n') == '56\n'
    print('OK')

if __name__ == '__main__':
    main()
