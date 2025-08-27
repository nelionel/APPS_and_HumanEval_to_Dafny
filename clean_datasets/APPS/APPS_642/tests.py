import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 5\n2 4 8 3 6\n') == 'NO'
    assert solve('10 5\n2 4 5 7 9\n') == 'YES'
    assert solve('10 9\n2 3 4 5 6 7 8 9 10\n') == 'NO'
    assert solve('5 2\n4 5\n') == 'NO'
    assert solve('123 13\n36 73 111 2 92 5 47 55 48 113 7 78 37\n') == 'YES'
    assert solve('10 10\n7 6 4 2 5 10 8 3 9 1\n') == 'NO'
    assert solve('12312 0\n') == 'YES'
    assert solve('9817239 1\n6323187\n') == 'YES'
    assert solve('1 1\n1\n') == 'NO'
    assert solve('5 4\n4 2 5 1\n') == 'NO'
    assert solve('5 3\n4 3 5\n') == 'NO'
    assert solve('500 3\n18 62 445\n') == 'YES'
    assert solve('500 50\n72 474 467 241 442 437 336 234 410 120 438 164 405 177 142 114 27 20 445 235 46 176 88 488 242 391 28 414 145 92 206 334 152 343 367 254 100 243 155 348 148 450 461 483 97 34 471 69 416 362\n') == 'NO'
    assert solve('500 8\n365 313 338 410 482 417 325 384\n') == 'YES'
    assert solve('1000000000 10\n2 3 5 6 8 9 123 874 1230 1000000000\n') == 'NO'
    assert solve('1000000000 10\n1 2 3 5 6 8 9 123 874 1230\n') == 'NO'
    assert solve('10 1\n1\n') == 'NO'
    assert solve('10 4\n1 2 4 5\n') == 'NO'
    assert solve('50 20\n22 33 17 23 27 5 26 31 41 20 8 24 6 3 4 29 40 25 13 16\n') == 'NO'
    assert solve('50 40\n14 27 19 30 31 20 28 11 37 29 23 33 7 26 22 16 1 6 18 3 47 36 38 2 48 9 41 8 5 50 4 45 44 25 39 12 43 42 40 46\n') == 'NO'
    print('OK')

if __name__ == '__main__':
    main()
