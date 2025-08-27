import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n') == '2\n1 4 \n'
    assert solve('9\n') == '3\n1 2 6 \n'
    assert solve('2\n') == '1\n2 \n'
    assert solve('1\n') == '1\n1 \n'
    assert solve('3\n') == '2\n1 2 \n'
    assert solve('1000\n') == '44\n1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 54 \n'
    assert solve('4\n') == '2\n1 3 \n'
    assert solve('6\n') == '3\n1 2 3 \n'
    assert solve('7\n') == '3\n1 2 4 \n'
    assert solve('8\n') == '3\n1 2 5 \n'
    assert solve('10\n') == '4\n1 2 3 4 \n'
    assert solve('11\n') == '4\n1 2 3 5 \n'
    assert solve('12\n') == '4\n1 2 3 6 \n'
    assert solve('13\n') == '4\n1 2 3 7 \n'
    assert solve('14\n') == '4\n1 2 3 8 \n'
    assert solve('15\n') == '5\n1 2 3 4 5 \n'
    assert solve('16\n') == '5\n1 2 3 4 6 \n'
    assert solve('20\n') == '5\n1 2 3 4 10 \n'
    assert solve('21\n') == '6\n1 2 3 4 5 6 \n'
    assert solve('22\n') == '6\n1 2 3 4 5 7 \n'
    print('OK')

if __name__ == '__main__':
    main()
