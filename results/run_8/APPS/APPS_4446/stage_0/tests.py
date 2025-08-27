import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 2 3 3\n7 10 50 12 1 8\n') == '5\n'
    assert solve('1 1 100 99\n100\n') == '1\n'
    assert solve('7 4 2 1\n1 3 5 4 2 7 6\n') == '6\n'
    assert solve('2 1 49 2\n50 50\n') == '0\n'
    assert solve('2 1 100 2\n1 101\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
