import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 1 1 1\n') == '15\n'
    assert solve('4\n2 2 2 2\n') == '7\n'
    assert solve('5\n1 2 4 5 8\n') == '7\n'
    assert solve('1\n64\n') == '1\n'
    assert solve('5\n2 2 2 2 2\n') == '15\n'
    assert solve('6\n1 2 3 4 5 6\n') == '7\n'
    assert solve('2\n70 70\n') == '1\n'
    assert solve('7\n4 9 16 25 36 49 64\n') == '127\n'
    assert solve('13\n64 65 40 26 36 46 53 31 63 11 2 46 59\n') == '15\n'
    assert solve('15\n66 34 43 45 61 14 12 67 38 25 55 9 30 41 16\n') == '15\n'
    assert solve('17\n44 57 54 57 54 65 40 57 59 16 39 51 32 51 20 9 8\n') == '511\n'
    assert solve('18\n22 41 40 8 36 48 23 5 58 12 26 44 53 49 3 56 58 57\n') == '127\n'
    assert solve('20\n20 34 51 40 70 64 14 30 24 20 6 1 70 28 38 43 9 60 31 69\n') == '2047\n'
    assert solve('5\n19 51 55 29 13\n') == '0\n'
    assert solve('6\n19 60 48 64 56 27\n') == '3\n'
    assert solve('7\n67 52 58 62 38 26 2\n') == '1\n'
    assert solve('7\n5 28 46 57 39 26 45\n') == '1\n'
    assert solve('7\n53 59 56 9 13 1 28\n') == '3\n'
    assert solve('10\n38 58 51 41 61 12 17 47 18 24\n') == '3\n'
    assert solve('10\n27 44 40 3 33 38 56 37 43 36\n') == '7\n'
    print('OK')

if __name__ == '__main__':
    main()
