import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1 1 8\n') == '2'
    assert solve('4 2 2 6\n') == '3'
    assert solve('3 7 4 6\n') == '1'
    assert solve('4 5 1 1\n') == '1'
    assert solve('12 12 1 1000\n') == '13'
    assert solve('12 1 1000 1000\n') == '1'
    assert solve('3 4 701 703\n') == '3'
    assert solve('12 12 13 1000000000\n') == '13'
    assert solve('3 4 999999999 1000000000\n') == '1'
    assert solve('5 6 1000000000 1000000000\n') == '1'
    assert solve('1 1 1 1\n') == '1'
    assert solve('12 1 100000011 100000024\n') == '13'
    assert solve('10 12 220000011 220000032\n') == '11'
    assert solve('1 1 1 1000000000\n') == '2'
    assert solve('1 1 999999999 1000000000\n') == '1'
    assert solve('1 1 1000000000 1000000000\n') == '1'
    assert solve('12 12 1 24\n') == '12'
    assert solve('12 12 876543210 1000000000\n') == '13'
    assert solve('5 11 654321106 654321117\n') == '4'
    assert solve('5 11 654321117 654321140\n') == '6'
    print('OK')

if __name__ == '__main__':
    main()
