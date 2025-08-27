import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n4 2 2 3\n') == '39\n'
    assert solve('6\n1 1 1 1 1 3\n') == '85\n'
    assert solve('1\n3\n') == '3\n'
    assert solve('7\n5 3 3 5 5 4 4\n') == '480\n'
    assert solve('8\n3 3 3 3 3 3 3 1\n') == '384\n'
    assert solve('15\n4 4 4 3 2 1 5 3 5 3 4 1 2 4 4\n') == '5661\n'
    assert solve('20\n4 5 3 4 5 4 2 4 2 1 5 3 3 1 4 1 2 4 4 3\n') == '10495\n'
    assert solve('28\n1 3 4 4 4 3 1 4 5 1 3 5 3 2 5 1 4 4 5 3 4 2 5 4 2 5 3 2\n') == '26461\n'
    assert solve('30\n1 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5\n') == '43348\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('2\n5 5\n') == '15\n'
    assert solve('5\n1 2 3 4 5\n') == '122\n'
    assert solve('5\n5 4 3 2 1\n') == '57\n'
    assert solve('8\n3 3 3 3 5 5 5 5\n') == '905\n'
    assert solve('11\n5 5 5 5 5 5 5 5 5 4 4\n') == '3544\n'
    assert solve('10\n1 3 1 4 2 2 2 5 2 3\n') == '1145\n'
    assert solve('19\n5 1 2 1 1 2 1 2 1 2 1 2 1 2 5 5 5 5 5\n') == '6535\n'
    assert solve('29\n3 1 3 3 1 2 2 3 5 3 2 2 3 2 5 2 3 1 5 4 3 4 1 3 3 3 4 4 4\n') == '21903\n'
    assert solve('30\n5 5 1 1 4 4 3 1 5 3 5 5 1 2 2 3 4 5 2 1 4 3 1 1 4 5 4 4 2 2\n') == '24339\n'
    assert solve('30\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '2744\n'
    print('OK')

if __name__ == '__main__':
    main()
