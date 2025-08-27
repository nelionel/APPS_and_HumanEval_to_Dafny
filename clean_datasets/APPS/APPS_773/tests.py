import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 0\n') == '3\n'
    assert solve('3 1\n1 1 3 2\n') == '5\n'
    assert solve('3 2\n1 1 3 2\n2 1 3 2\n') == '9\n'
    assert solve('3 2\n1 1 3 2\n2 1 3 1\n') == '-1\n'
    assert solve('50 0\n') == '50\n'
    assert solve('50 1\n2 31 38 25\n') == '50\n'
    assert solve('50 2\n2 38 41 49\n1 19 25 24\n') == '50\n'
    assert solve('50 10\n2 4 24 29\n1 14 49 9\n2 21 29 12\n2 2 46 11\n2 4 11 38\n2 3 36 8\n1 24 47 28\n2 23 40 32\n1 16 50 38\n1 31 49 38\n') == '-1\n'
    assert solve('50 20\n1 14 22 40\n1 23 41 3\n1 32 39 26\n1 8 47 25\n2 5 13 28\n2 2 17 32\n1 23 30 37\n1 33 45 49\n2 13 27 43\n1 30 32 2\n2 28 49 40\n2 33 35 32\n2 5 37 30\n1 45 45 32\n2 6 24 24\n2 28 44 16\n2 36 47 24\n1 5 11 9\n1 9 37 22\n1 28 40 24\n') == '-1\n'
    assert solve('50 1\n1 12 38 31\n') == '64\n'
    assert solve('50 2\n2 6 35 37\n1 19 46 44\n') == '-1\n'
    assert solve('50 10\n1 17 44 44\n2 32 40 4\n2 1 45 31\n1 27 29 16\n1 8 9 28\n2 1 34 16\n2 16 25 2\n2 17 39 32\n1 16 35 34\n1 1 28 12\n') == '-1\n'
    assert solve('50 20\n1 44 48 43\n1 15 24 9\n2 39 44 25\n1 36 48 35\n1 4 30 27\n1 31 44 15\n2 19 38 22\n2 18 43 24\n1 25 35 10\n2 38 43 5\n2 10 22 21\n2 5 19 30\n1 17 35 26\n1 17 31 10\n2 9 21 1\n2 29 34 10\n2 25 44 21\n2 13 33 13\n2 34 38 9\n2 23 43 4\n') == '-1\n'
    assert solve('50 1\n2 12 34 9\n') == '88\n'
    assert solve('50 2\n1 15 16 17\n2 12 35 41\n') == '50\n'
    assert solve('50 10\n2 31 38 4\n2 33 43 1\n2 33 46 21\n2 37 48 17\n1 12 46 33\n2 25 44 43\n1 12 50 2\n1 15 35 18\n2 9 13 35\n1 2 25 28\n') == '-1\n'
    assert solve('50 20\n1 7 49 43\n1 10 18 42\n2 10 37 24\n1 45 46 24\n2 5 36 33\n2 17 40 20\n1 22 30 7\n1 5 49 25\n2 18 49 21\n1 43 49 39\n2 9 25 23\n1 10 19 47\n2 36 48 10\n1 25 30 50\n1 15 49 13\n1 10 17 33\n2 8 33 7\n2 28 36 34\n2 40 40 16\n1 1 17 31\n') == '-1\n'
    assert solve('1 0\n') == '1\n'
    assert solve('1 1\n1 1 1 1\n') == '1\n'
    assert solve('50 1\n2 1 2 1\n') == '52\n'
    print('OK')

if __name__ == '__main__':
    main()
