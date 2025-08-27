import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4 5\n') == '6\n'
    assert solve('5 12 13\n') == '30\n'
    assert solve('45 28 53\n') == '630\n'
    assert solve('12 16 20\n') == '96\n'
    assert solve('24 10 26\n') == '120\n'
    assert solve('6 8 10\n') == '24\n'
    assert solve('35 84 91\n') == '1470\n'
    assert solve('24 7 25\n') == '84\n'
    assert solve('28 96 100\n') == '1344\n'
    assert solve('13 84 85\n') == '546\n'
    assert solve('8 15 17\n') == '60\n'
    assert solve('28 45 53\n') == '630\n'
    assert solve('77 36 85\n') == '1386\n'
    print('OK')

if __name__ == '__main__':
    main()
