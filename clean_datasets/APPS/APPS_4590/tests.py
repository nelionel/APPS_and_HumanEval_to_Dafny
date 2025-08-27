import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4 240\n60 90 120\n80 150 80 150\n') == '3\n'
    assert solve('3 4 730\n60 90 120\n80 150 80 150\n') == '7\n'
    assert solve('5 4 1\n1000000000 1000000000 1000000000 1000000000 1000000000\n1000000000 1000000000 1000000000 1000000000\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
