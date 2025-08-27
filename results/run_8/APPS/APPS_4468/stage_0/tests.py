import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 4\n0 3\n') == '7\n'
    assert solve('2 4\n0 5\n') == '8\n'
    assert solve('4 1000000000\n0 1000 1000000 1000000000\n') == '2000000000\n'
    assert solve('1 1\n0\n') == '1\n'
    assert solve('9 10\n0 3 5 7 100 110 200 300 311\n') == '67\n'
    print('OK')

if __name__ == '__main__':
    main()
