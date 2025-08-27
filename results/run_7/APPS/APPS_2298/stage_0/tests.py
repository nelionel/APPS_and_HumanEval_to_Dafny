import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n4 6 5\n1 1\n1 3\n1 5\n1 7\n1 9\n7 10 2\n7 8\n100 200\n') == '0 0 0 2 4 \n0 91 \n'
    assert solve('1\n199 200 1\n1 1000000000000000000\n') == '994974874371859201 \n'
    assert solve('1\n200 200 1\n1 1000000000000000000\n') == '0 \n'
    assert solve('1\n1 1 1\n1 1000000000000000000\n') == '0 \n'
    assert solve('1\n1 1 1\n1 2\n') == '0 \n'
    print('OK')

if __name__ == '__main__':
    main()
