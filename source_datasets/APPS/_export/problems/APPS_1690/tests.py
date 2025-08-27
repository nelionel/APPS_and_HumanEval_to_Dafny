import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 2 1 3 6\n') == '10'
    assert solve('5\n3 2 5 4 10\n') == '20'
    assert solve('4\n1 1 1 1\n') == '1'
    assert solve('1\n1000000000\n') == '1000000000'
    assert solve('2\n921 921\n') == '1841'
    assert solve('2\n1000000000 1\n') == '1'
    assert solve('11\n3 10 20 13 18 12 6 5 19 10 8\n') == '36'
    assert solve('19\n3 1 16 11 12 10 3 13 12 9 1 9 8 4 19 16 19 3 3\n') == '6'
    assert solve('4\n11 6 1 16\n') == '17'
    assert solve('19\n10 10 8 11 6 1 6 13 8 20 8 14 9 18 18 7 5 20 6\n') == '21'
    assert solve('12\n6 20 12 12 1 8 15 19 5 19 5 16\n') == '31'
    assert solve('2\n6 16\n') == '22'
    assert solve('8\n10 4 7 6 14 4 2 2\n') == '3'
    print('OK')

if __name__ == '__main__':
    main()
