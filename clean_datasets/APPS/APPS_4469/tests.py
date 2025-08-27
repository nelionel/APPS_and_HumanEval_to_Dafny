import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8\nL 1\nR 2\nR 3\n? 2\nL 4\n? 1\nL 5\n? 1\n') == '1\n1\n2\n'
    assert solve('10\nL 100\nR 100000\nR 123\nL 101\n? 123\nL 10\nR 115\n? 100\nR 110\n? 115\n') == '0\n2\n1\n'
    assert solve('6\nL 1\nR 2\nR 3\n? 2\nL 4\n? 1\n') == '1\n1\n'
    assert solve('7\nL 1\nR 2\nR 3\nL 4\nL 5\n? 1\n? 2\n') == '2\n1\n'
    print('OK')

if __name__ == '__main__':
    main()
