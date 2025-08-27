import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 2 2 2 2\n') == '3\n'
    assert solve('3\n1 1 1\n') == '0\n'
    assert solve('3\n3 3 3\n') == '3\n'
    assert solve('1\n1\n') == '0\n'
    assert solve('1\n963837006\n') == '321279002\n'
    assert solve('5\n1 3 3 5 3\n') == '5\n'
    assert solve('100\n5 5 2 4 5 4 4 4 4 2 5 3 4 2 4 4 1 1 5 3 2 2 1 3 3 2 5 3 4 5 1 3 5 4 4 4 3 1 4 4 3 4 5 2 5 4 2 1 2 2 3 5 5 5 1 4 5 3 1 4 2 2 5 1 5 3 4 1 5 1 2 2 3 5 1 3 2 4 2 4 2 2 4 1 3 5 2 2 2 3 3 4 3 2 2 5 5 4 2 5\n') == '106\n'
    assert solve('100\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 2 1 1 1 1 2 1 1 1 1 1 1 1 1 1 1 1 1 2 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 2 1 1 1 1 1 1 1 1 2 1 2 1 1 1 1 1 1 1 1\n') == '6\n'
    assert solve('3\n1 2 2\n') == '1\n'
    assert solve('3\n2 1 1\n') == '0\n'
    assert solve('4\n1 1 1 6\n') == '3\n'
    assert solve('6\n1 1 1 1 1 6\n') == '3\n'
    assert solve('6\n1 1 1 1 1 3\n') == '1\n'
    assert solve('10\n98 22 20 91 71 58 15 71 1 3\n') == '149\n'
    assert solve('6\n1 1 1 1 1 10\n') == '5\n'
    assert solve('57\n28 57 82 64 59 54 23 13 19 67 77 46 100 73 59 21 72 81 53 73 92 86 14 100 9 17 77 96 46 41 24 29 60 100 89 47 8 25 24 64 3 32 14 53 80 70 87 1 99 77 41 60 8 95 2 1 78\n') == '990\n'
    assert solve('10\n1 1 1 1 1 1 1 1 8 8\n') == '8\n'
    print('OK')

if __name__ == '__main__':
    main()
