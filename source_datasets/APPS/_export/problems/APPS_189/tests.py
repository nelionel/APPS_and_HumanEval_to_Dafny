import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n10 1 4\n') == '3 7\n'
    assert solve('5\n1 1 2 2 3\n') == '2 0\n'
    assert solve('1\n5\n') == '4 0\n'
    assert solve('2\n1 2\n') == '1 0\n'
    assert solve('3\n1 1 1\n') == '1 0\n'
    assert solve('5\n100 100 100 100 100\n') == '99 0\n'
    assert solve('113\n86 67 31 33 72 100 88 63 16 12 79 80 76 45 31 96 44 10 24 33 53 11 56 100 23 57 9 48 28 73 18 48 12 89 73 9 51 11 82 94 90 92 34 99 54 58 33 67 35 87 58 90 94 64 57 80 87 99 84 99 20 1 63 12 16 40 50 95 33 58 7 23 71 89 53 15 95 29 71 16 65 21 66 89 82 30 6 45 6 66 58 32 27 78 28 42 8 61 10 26 7 55 76 65 100 38 79 1 23 81 55 58 38\n') == '54 2787\n'
    assert solve('3\n96 93 70\n') == '92 24\n'
    assert solve('4\n100 54 93 96\n') == '94 45\n'
    assert solve('10\n75 94 58 66 98 95 87 74 65 78\n') == '76 104\n'
    assert solve('10\n89 65 98 94 52 71 67 88 70 79\n') == '72 113\n'
    assert solve('7\n91 54 87 88 79 62 62\n') == '78 82\n'
    assert solve('8\n94 56 100 70 91 79 74 60\n') == '75 96\n'
    assert solve('11\n1 1 1 1 1 1 1 1 1 2 3\n') == '2 0\n'
    assert solve('2\n1 3\n') == '2 0\n'
    assert solve('2\n1 10\n') == '2 7\n'
    assert solve('2\n1 100\n') == '2 97\n'
    assert solve('4\n1 3 9 9\n') == '4 10\n'
    assert solve('2\n2 4\n') == '3 0\n'
    assert solve('3\n1 1 10\n') == '2 7\n'
    print('OK')

if __name__ == '__main__':
    main()
