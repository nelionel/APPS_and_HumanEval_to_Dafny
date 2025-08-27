import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n2 8\n') == 'biceps\n'
    assert solve('3\n5 1 10\n') == 'back\n'
    assert solve('7\n3 3 2 7 9 6 8\n') == 'chest\n'
    assert solve('4\n5 6 6 2\n') == 'chest\n'
    assert solve('5\n8 2 2 6 3\n') == 'chest\n'
    assert solve('6\n8 7 2 5 3 4\n') == 'chest\n'
    assert solve('8\n7 2 9 10 3 8 10 6\n') == 'chest\n'
    assert solve('9\n5 4 2 3 4 4 5 2 2\n') == 'chest\n'
    assert solve('10\n4 9 8 5 3 8 8 10 4 2\n') == 'biceps\n'
    assert solve('11\n10 9 7 6 1 3 9 7 1 3 5\n') == 'chest\n'
    assert solve('12\n24 22 6 16 5 21 1 7 2 19 24 5\n') == 'chest\n'
    assert solve('13\n24 10 5 7 16 17 2 7 9 20 15 2 24\n') == 'chest\n'
    assert solve('14\n13 14 19 8 5 17 9 16 15 9 5 6 3 7\n') == 'back\n'
    assert solve('15\n24 12 22 21 25 23 21 5 3 24 23 13 12 16 12\n') == 'chest\n'
    assert solve('16\n12 6 18 6 25 7 3 1 1 17 25 17 6 8 17 8\n') == 'biceps\n'
    assert solve('17\n13 8 13 4 9 21 10 10 9 22 14 23 22 7 6 14 19\n') == 'chest\n'
    assert solve('18\n1 17 13 6 11 10 25 13 24 9 21 17 3 1 17 12 25 21\n') == 'back\n'
    assert solve('19\n22 22 24 25 19 10 7 10 4 25 19 14 1 14 3 18 4 19 24\n') == 'chest\n'
    assert solve('20\n9 8 22 11 18 14 15 10 17 11 2 1 25 20 7 24 4 25 9 20\n') == 'chest\n'
    assert solve('1\n10\n') == 'chest\n'
    print('OK')

if __name__ == '__main__':
    main()
