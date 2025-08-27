import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n50 30 20 10\n15 10 7 3\n') == '2\n'
    assert solve('4 4\n29 25 13 10\n20 9 3 0\n') == '1\n'
    assert solve('4 4\n29 25 13 0\n20 9 8 0\n') == '3\n'
    assert solve('4 4\n29 25 13 9\n20 9 8 0\n') == '2\n'
    assert solve('4 4\n29 25 13 9\n3 2 1 0\n') == '4\n'
    assert solve('4 1\n29 25 13 9\n3 2 1 0\n') == '1\n'
    assert solve('4 2\n29 28 13 9\n1 1 1 0\n') == '1\n'
    assert solve('4 2\n29 28 27 9\n1 1 1 0\n') == '1\n'
    assert solve('4 4\n29 25 13 10\n20 9 8 0\n') == '2\n'
    assert solve('1 1\n5\n5\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
