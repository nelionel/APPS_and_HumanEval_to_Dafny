import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n0 2 1\n') == '16'
    assert solve('2\n1 1\n') == '4'
    assert solve('1\n1\n') == '0'
    assert solve('3\n1 3 3\n') == '36'
    assert solve('3\n3 2 3\n') == '32'
    assert solve('5\n2 10 6 3 1\n') == '140'
    assert solve('5\n6 4 10 5 10\n') == '316'
    assert solve('100\n23 39 85 46 97 72 41 70 37 18 8 40 33 61 12 79 51 78 61 66 85 97 78 14 70 47 100 40 15 40 61 52 19 30 14 91 82 56 10 6 68 24 97 61 31 78 18 45 88 6 37 38 51 86 37 42 58 30 79 56 50 14 61 18 13 20 57 3 93 15 24 74 32 21 71 93 2 66 25 75 75 10 86 82 30 31 6 49 15 33 100 35 1 96 87 83 29 21 41 22\n') == '921748'
    assert solve('100\n47 79 39 24 51 37 29 54 96 100 48 80 32 98 27 88 73 36 79 11 33 78 87 94 27 55 21 1 24 6 83 27 7 66 27 91 12 35 43 17 57 46 78 19 20 61 29 89 6 73 51 82 48 14 33 81 37 51 34 64 57 19 1 96 49 81 34 27 84 49 72 56 47 37 50 23 58 53 78 82 25 66 13 10 61 3 73 96 64 59 38 48 12 61 96 81 37 80 83 39\n') == '1005500'
    assert solve('3\n2 1 3\n') == '28'
    assert solve('3\n1 1 2\n') == '20'
    assert solve('3\n3 1 1\n') == '12'
    assert solve('3\n4 5 5\n') == '60'
    assert solve('3\n2 1 4\n') == '36'
    assert solve('3\n1 2 2\n') == '24'
    assert solve('3\n5 2 2\n') == '24'
    assert solve('3\n3 2 5\n') == '48'
    assert solve('3\n10 1 8\n') == '68'
    assert solve('3\n4 2 5\n') == '48'
    assert solve('3\n8 6 1\n') == '32'
    print('OK')

if __name__ == '__main__':
    main()
