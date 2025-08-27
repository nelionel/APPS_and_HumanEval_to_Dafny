import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n4 3\n1 2 1 3\n10 6\n8 7 1 8 3 7 5 10 8 9\n5 10\n20 100 50 20 100500\n10 25\n24 24 24 24 24 24 24 24 24 24\n8 8\n1 2 3 4 5 6 7 8\n') == '6\n18\n0\n227\n8\n'
    assert solve('1\n1 1000000000\n99999999\n') == '900000002\n'
    assert solve('1\n5 3\n20 100 50 20 1005002\n') == '11\n'
    print('OK')

if __name__ == '__main__':
    main()
