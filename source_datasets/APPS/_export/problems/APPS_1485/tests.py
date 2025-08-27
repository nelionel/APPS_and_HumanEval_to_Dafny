import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 6\n2\n') == '11\n'
    assert solve('1 6\n7\n') == '14\n'
    assert solve('2 10\n13 7\n') == '36\n'
    assert solve('10 10\n9 3 6 6 3 3 6 3 6 9\n') == '25\n'
    assert solve('10 10\n4 8 4 10 2 10 8 10 4 6\n') == '25\n'
    assert solve('2 1000000000\n2 1000000000\n') == '28926258177\n'
    assert solve('5 1000000000\n812747000 266266300 444091950 694572960 414735290\n') == '28926258177\n'
    assert solve('5 22\n14 7 14 21 14\n') == '79\n'
    assert solve('6 23\n16 16 16 8 8 8\n') == '84\n'
    assert solve('2 20\n9 9\n') == '69\n'
    assert solve('1 24\n10\n') == '161\n'
    assert solve('5 20\n11 11 11 11 11\n') == '94\n'
    assert solve('5 21\n12 12 12 12 12\n') == '84\n'
    assert solve('1 1000000000\n1000000000\n') == '281663002102\n'
    assert solve('1 922296375\n922296375\n') == '27056297616\n'
    assert solve('1 1000000000\n12\n') == '54449863180\n'
    print('OK')

if __name__ == '__main__':
    main()
