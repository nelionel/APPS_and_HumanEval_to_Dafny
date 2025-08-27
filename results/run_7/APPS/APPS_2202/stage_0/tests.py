import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 10\n3 4 7 2\n') == '16\n'
    assert solve('10 12\n16 3 24 13 9 8 7 5 12 12\n') == '13\n'
    assert solve('2 2\n9 9\n') == '2\n'
    assert solve('2 2\n8 8\n') == '0\n'
    assert solve('5 50\n1 1 1 1 1\n') == '5\n'
    assert solve('5 50\n100 150 200 100 50\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
