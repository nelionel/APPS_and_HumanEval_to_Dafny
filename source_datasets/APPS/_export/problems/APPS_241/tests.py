import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1 1 2\n1\n') == 'Correct\n'
    assert solve('3 1 1 3\n2\n') == 'Correct\n'
    assert solve('2 1 1 3\n2\n') == 'Incorrect\n'
    assert solve('3 1 1 5\n3\n') == 'Correct\n'
    assert solve('3 2 1 5\n1 5\n') == 'Correct\n'
    assert solve('3 2 1 5\n1 1\n') == 'Correct\n'
    assert solve('3 2 1 5\n5 5\n') == 'Correct\n'
    assert solve('3 2 1 5\n1 6\n') == 'Incorrect\n'
    assert solve('3 2 5 10\n1 10\n') == 'Incorrect\n'
    assert solve('6 5 3 6\n4 4 4 4 4\n') == 'Incorrect\n'
    assert solve('100 50 68 97\n20 42 93 1 98 6 32 11 48 46 82 96 24 73 40 100 99 10 55 87 65 80 97 54 59 48 30 22 16 92 66 2 22 60 23 81 64 60 34 60 99 99 4 70 91 99 30 20 41 96\n') == 'Incorrect\n'
    assert solve('100 50 1 2\n1 1 2 1 1 2 2 1 1 1 1 1 2 2 1 2 1 2 2 1 1 1 2 2 2 1 1 2 1 1 1 1 2 2 1 1 1 1 1 2 1 1 1 2 1 2 2 2 1 2\n') == 'Correct\n'
    assert solve('100 99 1 2\n2 1 1 1 2 2 1 1 1 2 2 2 1 2 1 1 2 1 1 2 1 2 2 1 2 1 2 1 2 1 2 2 2 2 1 1 1 1 1 2 1 2 2 1 2 2 2 1 1 1 1 1 2 2 2 2 1 2 2 1 1 1 2 1 1 2 1 1 2 1 2 1 2 1 1 1 1 2 1 1 1 1 1 2 2 2 1 1 1 1 2 2 2 2 1 1 2 2 2\n') == 'Correct\n'
    assert solve('3 2 2 100\n40 1\n') == 'Incorrect\n'
    assert solve('3 2 2 3\n4 4\n') == 'Incorrect\n'
    assert solve('5 2 2 4\n2 2\n') == 'Correct\n'
    assert solve('5 1 1 4\n1\n') == 'Correct\n'
    assert solve('9 7 1 4\n4 3 3 2 2 4 1\n') == 'Correct\n'
    assert solve('9 5 2 3\n4 2 4 3 3\n') == 'Incorrect\n'
    assert solve('6 3 1 3\n1 4 2\n') == 'Incorrect\n'
    print('OK')

if __name__ == '__main__':
    main()
