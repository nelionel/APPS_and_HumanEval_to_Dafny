import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n5 4 3 2 1\n4\n1 1 1 1\n') == '1\n2\n1 1\n4 2\n'
    assert solve('5\n1 2 3 4 5\n1\n15\n') == '0\n0\n'
    assert solve('5\n1 2 3 4 5\n4\n1 2 3 4\n') == '1\n1\n3 1\n'
    assert solve('1\n-42\n1\n-86\n') == '44\n0\n'
    assert solve('1\n-21\n10\n-43 6 -46 79 -21 93 -36 -38 -67 1\n') == '1\n1\n1 3\n'
    assert solve('10\n87 -92 -67 -100 -88 80 -82 -59 81 -72\n10\n-50 30 30 77 65 92 -60 -76 -29 -15\n') == '0\n2\n4 4\n9 6\n'
    assert solve('6\n1 2 3 4 5 11\n1\n3\n') == '7\n1\n6 1\n'
    assert solve('2\n-2 -17\n2\n11 -9\n') == '5\n1\n1 1\n'
    print('OK')

if __name__ == '__main__':
    main()
