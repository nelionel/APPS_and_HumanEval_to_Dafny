import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n8 8\n') == 'Bob\n'
    assert solve('4\n3 1 4 1\n') == 'Alice\n'
    assert solve('4\n42 49 42 42\n') == 'Bob\n'
    assert solve('8\n11 21 31 41 41 31 21 11\n') == 'Alice\n'
    assert solve('10\n21 4 7 21 18 38 12 17 21 13\n') == 'Alice\n'
    assert solve('12\n33 26 11 11 32 25 18 24 27 47 28 7\n') == 'Alice\n'
    assert solve('14\n4 10 7 13 27 28 13 34 16 18 39 26 29 22\n') == 'Alice\n'
    assert solve('16\n47 27 33 49 2 47 48 9 37 39 5 24 38 38 4 32\n') == 'Alice\n'
    assert solve('18\n38 48 13 15 18 16 44 46 17 30 16 33 43 12 9 48 31 37\n') == 'Alice\n'
    assert solve('20\n28 10 4 31 4 49 50 1 40 43 31 49 34 16 34 38 50 40 10 10\n') == 'Alice\n'
    assert solve('22\n37 35 37 35 39 42 35 35 49 50 42 35 40 36 35 35 35 43 35 35 35 35\n') == 'Bob\n'
    assert solve('24\n31 6 41 46 36 37 6 50 50 6 6 6 6 6 6 6 39 45 40 6 35 6 6 6\n') == 'Bob\n'
    assert solve('26\n8 47 49 44 33 43 33 8 29 41 8 8 8 8 8 8 41 47 8 8 8 8 43 8 32 8\n') == 'Bob\n'
    assert solve('28\n48 14 22 14 14 14 14 14 47 39 14 36 14 14 49 41 36 45 14 34 14 14 14 14 14 45 25 41\n') == 'Bob\n'
    assert solve('30\n7 47 7 40 35 37 7 42 40 7 7 7 7 7 35 7 47 7 34 7 7 33 7 7 41 7 46 33 44 7\n') == 'Bob\n'
    assert solve('50\n44 25 36 44 25 7 28 33 35 16 31 17 50 48 6 42 47 36 9 11 31 27 28 20 34 47 24 44 38 50 46 9 38 28 9 10 28 42 37 43 29 42 38 43 41 25 12 29 26 36\n') == 'Alice\n'
    assert solve('50\n42 4 18 29 37 36 41 41 34 32 1 50 15 25 46 22 9 38 48 49 5 50 2 14 15 10 27 34 46 50 30 6 19 39 45 36 39 50 8 13 13 24 27 5 25 19 42 46 11 30\n') == 'Alice\n'
    assert solve('50\n40 9 43 18 39 35 35 46 48 49 26 34 28 50 14 34 17 3 13 8 8 48 17 43 42 21 43 30 45 12 43 13 25 30 39 5 19 3 19 6 12 30 19 46 48 24 14 33 6 19\n') == 'Alice\n'
    assert solve('50\n11 6 26 45 49 26 50 31 21 21 10 19 39 50 16 8 39 35 29 14 17 9 34 13 44 28 20 23 32 37 16 4 21 40 10 42 2 2 38 30 9 24 42 30 30 15 18 38 47 12\n') == 'Alice\n'
    assert solve('50\n20 12 45 12 15 49 45 7 27 20 32 47 50 16 37 4 9 33 5 27 6 18 42 35 21 9 27 14 50 24 23 5 46 12 29 45 17 38 20 12 32 27 43 49 17 4 45 2 50 4\n') == 'Alice\n'
    print('OK')

if __name__ == '__main__':
    main()
