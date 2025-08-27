import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1\n1\n') == '1\n'
    assert solve('4 2\n6 3 8 1\n') == '2\n'
    assert solve('94 58\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 29 58 1 1 1 29 58 58 1 1 29 1 1 1 1 2 1 58 1 1 2 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 2 1 1 1 29 1 1 1 1 1 58 1 29 1 1 1 1 1 1 1 1 1 1 1 1 58 1 1 1 1 1 2 1 1 1\n') == '5\n'
    assert solve('6 76\n1 38 1 1 1 1\n') == '0\n'
    assert solve('16 53\n53 1 1 1 1 1 53 1 1 1 1 1 1 1 1 1\n') == '0\n'
    assert solve('13 16\n2 1 1 1 1 1 1 1 1 1 1 1 1\n') == '0\n'
    assert solve('90 45\n15 1 1 1 1 3 1 1 5 3 5 1 1 15 15 3 1 15 1 1 1 15 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 15 1 1 1 1 1 1 1 1 1 15 1 1 1 1 5 1 1 1 1 15 1 1 1 15 1 1 1 1 1 1 1 1 3 1 1 15 3 1 1 1 15 15 1 1 1 1 15\n') == '5\n'
    assert solve('9 209\n2 7 31 673 853 1669 5821 7621 16677\n') == '0\n'
    assert solve('8 27\n8 3 9 8 3 10 7 1\n') == '0\n'
    assert solve('50 5\n1 5 11 10 3 6 9 3 9 6 1 1 4 7 8 6 11 2 6 10 4 1 8 11 5 6 5 6 7 2 2 3 1 10 8 8 2 10 7 3 8 10 11 7 3 2 10 11 7 4\n') == '0\n'
    assert solve('16 1\n2 6 1 11 5 9 5 9 7 5 8 5 3 2 7 2\n') == '16\n'
    assert solve('13 38\n1 10 4 1 5 5 4 4 8 4 11 1 9\n') == '0\n'
    assert solve('5 15\n10 9 5 2 2\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
