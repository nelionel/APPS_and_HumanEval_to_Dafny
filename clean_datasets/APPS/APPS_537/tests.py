import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('18 2\n') == '3 6 9\n'
    assert solve('9 10\n') == '0 0 9\n'
    assert solve('1000000000000 5\n') == '83333333333 416666666665 500000000002\n'
    assert solve('1000000000000 499999999999\n') == '1 499999999999 500000000000\n'
    assert solve('1 1\n') == '0 0 1\n'
    assert solve('5 3\n') == '0 0 5\n'
    assert solve('42 6\n') == '3 18 21\n'
    assert solve('1000000000000 1000\n') == '499500499 499500499000 500000000501\n'
    assert solve('999999999999 999999\n') == '499999 499998500001 500000999999\n'
    assert solve('732577309725 132613\n') == '2762066 366285858458 366288689201\n'
    assert solve('152326362626 15\n') == '4760198832 71402982480 76163181314\n'
    assert solve('2 1\n') == '0 0 2\n'
    assert solve('1000000000000 500000000000\n') == '0 0 1000000000000\n'
    assert solve('100000000000 50000000011\n') == '0 0 100000000000\n'
    assert solve('1000000000000 32416187567\n') == '15 486242813505 513757186480\n'
    assert solve('1000000000000 7777777777\n') == '64 497777777728 502222222208\n'
    assert solve('1000000000000 77777777777\n') == '6 466666666662 533333333332\n'
    assert solve('100000000000 578485652\n') == '86 49749766072 50250233842\n'
    assert solve('999999999999 10000000000\n') == '49 490000000000 509999999950\n'
    assert solve('7 2\n') == '1 2 4\n'
    print('OK')

if __name__ == '__main__':
    main()
