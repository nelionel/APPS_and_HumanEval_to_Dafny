import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 3\n') == '6'
    assert solve('5\n999999999 999999999 999999999 999999999 999999999\n') == '3999999996'
    assert solve('1\n1\n') == '0'
    assert solve('15\n39 52 88 78 46 95 84 98 55 3 68 42 6 18 98\n') == '870'
    assert solve('15\n59 96 34 48 8 72 67 90 15 85 7 90 97 47 25\n') == '840'
    assert solve('15\n87 37 91 29 58 45 51 74 70 71 47 38 91 89 44\n') == '922'
    assert solve('15\n11 81 49 7 11 14 30 67 29 50 90 81 77 18 59\n') == '674'
    assert solve('15\n39 21 95 89 73 90 9 55 85 32 30 21 68 59 82\n') == '848'
    assert solve('15\n59 70 48 54 26 67 84 39 40 18 77 69 70 88 93\n') == '902'
    assert solve('15\n87 22 98 32 88 36 72 31 100 97 17 16 60 22 20\n') == '798'
    assert solve('15\n15 63 51 13 37 9 43 19 55 79 57 60 50 59 31\n') == '632'
    assert solve('1\n4\n') == '4'
    assert solve('2\n1 4\n') == '4'
    assert solve('3\n1 2 4\n') == '6'
    assert solve('2\n9 3\n') == '12'
    assert solve('2\n1000000000 1001\n') == '1000000000'
    assert solve('3\n1 8 4\n') == '12'
    assert solve('3\n7 4 4\n') == '8'
    assert solve('5\n2 3 4 5 3\n') == '14'
    assert solve('2\n4 5\n') == '4'
    print('OK')

if __name__ == '__main__':
    main()
