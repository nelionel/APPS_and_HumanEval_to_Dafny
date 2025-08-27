import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n4 3 2 2 3\n') == '2\n'
    assert solve('7\n3 3 4 4 4 3 3\n') == '2\n'
    assert solve('3\n1 3 5\n') == '3\n'
    assert solve('1\n1000\n') == '1\n'
    assert solve('15\n67 67 65 65 66 66 66 68 67 67 67 65 65 66 70\n') == '2\n'
    assert solve('15\n17 17 18 17 16 16 17 17 15 15 13 12 12 14 15\n') == '2\n'
    assert solve('20\n10 6 25 38 8 4 22 40 28 45 23 33 18 39 28 26 40 4 14 47\n') == '20\n'
    assert solve('20\n6 5 5 7 12 12 12 12 7 41 35 28 28 28 28 13 12 12 7 6\n') == '9\n'
    assert solve('20\n6 9 29 29 1 1 2 8 9 2 13 37 37 37 37 24 14 17 37 37\n') == '13\n'
    assert solve('20\n1 13 12 7 25 25 46 39 39 18 25 18 8 8 18 42 29 34 34 3\n') == '16\n'
    assert solve('20\n39 38 36 36 37 39 39 19 18 18 20 31 31 15 15 16 16 16 48 48\n') == '5\n'
    assert solve('20\n34 34 35 15 14 14 12 12 18 24 24 25 4 4 14 14 14 14 37 36\n') == '9\n'
    assert solve('20\n34 20 41 21 45 30 4 42 42 21 21 41 43 36 25 49 25 25 44 28\n') == '17\n'
    assert solve('20\n24 20 23 33 22 18 42 47 47 50 38 37 27 12 25 24 24 43 17 24\n') == '17\n'
    assert solve('20\n27 20 19 19 20 19 19 22 48 48 49 35 33 33 33 33 47 46 45 45\n') == '5\n'
    assert solve('20\n34 42 41 41 20 29 37 46 7 37 31 20 20 26 26 34 34 2 35 35\n') == '14\n'
    assert solve('20\n40 34 34 35 35 35 37 34 34 34 32 32 33 36 35 33 33 34 35 35\n') == '2\n'
    assert solve('20\n33 31 31 32 42 42 29 35 33 32 32 34 28 28 5 37 2 44 44 4\n') == '10\n'
    assert solve('20\n25 4 11 48 5 4 4 34 20 20 7 28 43 43 12 10 5 33 33 34\n') == '14\n'
    assert solve('20\n18 18 50 31 47 25 14 13 17 14 37 5 50 41 41 8 9 41 49 13\n') == '18\n'
    print('OK')

if __name__ == '__main__':
    main()
