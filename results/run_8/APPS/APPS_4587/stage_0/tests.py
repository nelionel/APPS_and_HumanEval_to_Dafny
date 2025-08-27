import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n1 5\n2 4\n3 6\n') == '3\n'
    assert solve('3\n1 1 1\n2 2 2\n3 3 3\n') == '27\n'
    assert solve('6\n3 14 159 2 6 53\n58 9 79 323 84 6\n2643 383 2 79 50 288\n') == '87\n'
    print('OK')

if __name__ == '__main__':
    main()
