import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 10 3\n2 2 2 2\n') == '1\n'
    assert solve('4 80 20\n3 2 1 4\n') == '0\n'
    assert solve('5 10 10\n1000 1 1 1 1\n') == '4\n'
    assert solve('10 300 100\n20 1 3 10 8 5 3 6 4 3\n') == '1\n'
    assert solve('10 300 100\n20 25 68 40 60 37 44 85 23 96\n') == '8\n'
    assert solve('1 1 1\n1\n') == '0\n'
    assert solve('1 2 1\n1\n') == '0\n'
    assert solve('2 2 2\n1 10000\n') == '1\n'
    assert solve('2 10000 1\n1 9999\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
