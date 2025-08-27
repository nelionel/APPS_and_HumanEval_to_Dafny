import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 4\n5 -1 3 4 -1\n') == '5\n'
    assert solve('3 0\n-1 2 -3\n') == '4\n'
    assert solve('4 -1\n-2 1 -2 3\n') == '3\n'
    assert solve('1 1000000001\n1000000000\n') == '1\n'
    assert solve('1 1000000000\n1000000000\n') == '0\n'
    assert solve('1 -999999999\n-1000000000\n') == '1\n'
    assert solve('1 -999999999\n-999999999\n') == '0\n'
    assert solve('1 902894468\n700839779\n') == '1\n'
    assert solve('1 80564770\n-943725856\n') == '1\n'
    assert solve('5 450402558\n-840167367 -231820501 586187125 -627664644 -428228185\n') == '14\n'
    assert solve('10 -196228170\n-181402541 328251238 624722764 682518931 783857631 969228879 547715844 -149364638 823684584 833196798\n') == '0\n'
    assert solve('1 -100000000000000\n1\n') == '0\n'
    assert solve('1 100000000000000\n3\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
