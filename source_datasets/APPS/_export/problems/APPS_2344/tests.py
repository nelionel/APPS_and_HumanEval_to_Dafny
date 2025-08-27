import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n10 9 2\n20 33 1\n30 115 1\n5 3 2\n') == '32\n'
    assert solve('3\n40 1 2\n1000 1100 5\n300 2 1\n') == '1337\n'
    assert solve('8\n58 29 4\n40 74 5\n54 27 1\n18 74 4\n5 8 1\n25 18 3\n90 28 3\n3 7 5\n') == '147\n'
    assert solve('1\n10 4 44\n') == '10\n'
    print('OK')

if __name__ == '__main__':
    main()
