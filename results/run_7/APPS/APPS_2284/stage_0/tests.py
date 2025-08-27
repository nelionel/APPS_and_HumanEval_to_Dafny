import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8 4\n3 8 7 9 9 4 6 8\n2 5 9 4 3 8 9 1\n') == '32'
    assert solve('10 6\n60 8 63 72 1 100 23 59 71 59\n81 27 66 53 46 64 86 27 41 82\n') == '472'
    assert solve('13 13\n93 19 58 34 96 7 35 46 60 5 36 40 41\n57 3 42 68 26 85 25 45 50 21 60 23 79\n') == '1154'
    assert solve('12 1\n49 49 4 16 79 20 86 94 43 55 45 17\n15 36 51 20 83 6 83 80 72 22 66 100\n') == '10'
    assert solve('1 1\n96\n86\n') == '182'
    print('OK')

if __name__ == '__main__':
    main()
