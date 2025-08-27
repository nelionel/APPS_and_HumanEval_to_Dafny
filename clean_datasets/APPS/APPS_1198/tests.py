import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5\n1 2 3\n') == '6\n'
    assert solve('12 10\n1 1 10 10 10 10 10 10 9 10 10 10\n') == '92\n'
    assert solve('7 2\n2 3 6 4 5 7 1\n') == '17\n'
    assert solve('8 4\n1 3 4 5 5 3 4 1\n') == '23\n'
    assert solve('15 5\n11 15 16 24 24 28 36 40 49 49 53 55 66 73 100\n') == '547\n'
    assert solve('11 10\n58 97 93 74 59 59 76 59 59 59 30\n') == '665\n'
    assert solve('1 1\n1\n') == '0\n'
    assert solve('15 5\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '12\n'
    assert solve('15 10\n2 3 3 3 3 3 3 3 3 3 3 3 3 3 1\n') == '39\n'
    assert solve('15 10\n4 5 5 5 5 5 5 5 5 5 5 5 5 5 1\n') == '65\n'
    assert solve('15 15\n47 48 48 48 48 48 48 48 48 48 48 48 48 48 25\n') == '671\n'
    assert solve('15 10\n94 87 72 62 55 53 51 50 48 41 39 24 15 7 2\n') == '659\n'
    assert solve('15 5\n1 67 1 100 67 34 67 34 34 1 1 34 34 1 67\n') == '508\n'
    assert solve('9 10\n20 54 35 72 35 35 64 39 34\n') == '388\n'
    assert solve('10 10\n48 87 96 87 87 87 87 87 87 86\n') == '791\n'
    assert solve('12 10\n76 77 82 77 97 77 77 77 77 77 77 48\n') == '842\n'
    assert solve('13 10\n94 95 95 95 95 95 95 95 95 95 95 95 76\n') == '1120\n'
    assert solve('14 10\n16 82 72 72 72 72 72 72 72 72 72 72 81 71\n') == '898\n'
    assert solve('15 10\n31 91 91 91 91 91 91 91 91 99 91 91 91 91 90\n') == '1221\n'
    assert solve('100 5\n3 4 9 4 2 6 3 3 9 4 4 1 9 9 9 6 10 9 3 7 7 1 5 7 1 8 2 10 10 5 6 3 5 7 8 9 7 5 4 6 5 3 2 10 1 8 9 5 7 6 10 6 3 9 5 3 8 8 7 3 1 8 8 4 4 4 6 2 2 5 5 3 5 3 4 10 7 7 6 4 6 5 10 9 4 5 9 4 1 2 2 4 8 1 3 5 6 9 1 2\n') == '488\n'
    print('OK')

if __name__ == '__main__':
    main()
