import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('11 3 2\nooxxxoxxxoo\n') == '6\n'
    assert solve('5 2 3\nooxoo\n') == '1\n5\n'
    assert solve('5 1 0\nooooo\n') == ''
    assert solve('16 4 3\nooxxoxoxxxoxoxxo\n') == '11\n16\n'
    print('OK')

if __name__ == '__main__':
    main()
