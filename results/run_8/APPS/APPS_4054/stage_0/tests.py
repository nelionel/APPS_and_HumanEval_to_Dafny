import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 4 6 8 10\n') == '1\n'
    assert solve('50 27 17 31 89\n') == '4\n'
    assert solve('50 87 29 81 21\n') == '5\n'
    assert solve('74 21 36 68 80\n') == '9\n'
    assert solve('75 82 48 95 12\n') == '3\n'
    assert solve('41 85 14 43 23\n') == '5\n'
    assert solve('94 28 3 29 9\n') == '1\n'
    assert solve('94 21 36 89 20\n') == '5\n'
    assert solve('60 92 82 71 53\n') == '10\n'
    assert solve('46 68 3 0 51\n') == '0\n'
    assert solve('12 39 3 50 84\n') == '1\n'
    assert solve('12 31 47 31 84\n') == '4\n'
    assert solve('79 2 93 92 16\n') == '2\n'
    assert solve('65 46 3 77 81\n') == '1\n'
    assert solve('31 38 47 26 13\n') == '3\n'
    assert solve('42 9 59 19 24\n') == '2\n'
    assert solve('51 19 70 5 78\n') == '0\n'
    assert solve('51 56 14 99 21\n') == '5\n'
    assert solve('28 49 58 47 54\n') == '6\n'
    assert solve('3 26 69 33 18\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
