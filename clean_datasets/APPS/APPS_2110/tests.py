import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 24 60 15\n16 0\n17 15\n') == '0 0\n\n'
    assert solve('2 24 60 16\n16 0\n17 15\n') == '1 0\n2 \n'
    assert solve('10 24 60 8\n10 59\n21 56\n0 42\n21 27\n5 24\n5 53\n16 5\n5 22\n10 11\n10 46\n') == '1 5\n1 \n'
    assert solve('9 3 24 9\n1 15\n0 6\n0 22\n2 22\n2 7\n1 7\n1 23\n2 14\n0 14\n') == '5 7\n1 2 7 8 9 \n'
    assert solve('9 24 60 21\n1 36\n2 35\n2 16\n2 55\n1 16\n0 35\n0 55\n1 56\n0 15\n') == '5 16\n1 2 6 8 9 \n'
    assert solve('10 11 12 6\n9 5\n8 5\n9 11\n7 5\n10 5\n1 5\n2 11\n3 5\n2 5\n3 11\n') == '0 5\n\n'
    assert solve('1 1 2 1\n0 1\n') == '0 0\n\n'
    print('OK')

if __name__ == '__main__':
    main()
