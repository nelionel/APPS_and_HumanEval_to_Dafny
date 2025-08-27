import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n') == '0\n2 1 4 \n'
    assert solve('2\n') == '1\n1 1 \n'
    assert solve('3\n') == '0\n1\n3 \n'
    assert solve('5\n') == '1\n3\n1 2 5 \n'
    assert solve('6\n') == '1\n3 1 4 5 \n'
    assert solve('7\n') == '0\n3\n1 6 7 \n'
    assert solve('8\n') == '0\n4 1 4 5 8 \n'
    assert solve('9\n') == '1\n5\n1 2 3 8 9 \n'
    assert solve('10\n') == '1\n5 1 4 5 8 9 \n'
    assert solve('11\n') == '0\n5\n1 2 9 10 11 \n'
    assert solve('12\n') == '0\n6 1 4 5 8 9 12 \n'
    assert solve('13\n') == '1\n7\n1 2 3 4 11 12 13 \n'
    assert solve('14\n') == '1\n7 1 4 5 8 9 12 13 \n'
    assert solve('15\n') == '0\n7\n1 2 3 12 13 14 15 \n'
    assert solve('16\n') == '0\n8 1 4 5 8 9 12 13 16 \n'
    assert solve('17\n') == '1\n9\n1 2 3 4 5 14 15 16 17 \n'
    assert solve('18\n') == '1\n9 1 4 5 8 9 12 13 16 17 \n'
    assert solve('19\n') == '0\n9\n1 2 3 4 15 16 17 18 19 \n'
    assert solve('20\n') == '0\n10 1 4 5 8 9 12 13 16 17 20 \n'
    assert solve('21\n') == '1\n11\n1 2 3 4 5 6 17 18 19 20 21 \n'
    print('OK')

if __name__ == '__main__':
    main()
