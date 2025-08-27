import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2 1 49\n5 20 50\n6 20 50\n5 3 8\n9 13 22\n') == '1 49 \n10 20 30 40 50 \n20 26 32 38 44 50 \n3 8 13 18 23 \n1 4 7 10 13 16 19 22 25 \n'
    assert solve('1\n2 1 49\n') == '1 49 \n'
    print('OK')

if __name__ == '__main__':
    main()
