import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 1 2 1 2\n') == 'First\n'
    assert solve('3 3 1 1 1\n') == 'Second\n'
    assert solve('4 5 3 1 5\n') == 'Friendship\n'
    assert solve('1000 1000 1000 1000 1000\n') == 'Friendship\n'
    assert solve('1 1 1 1 1\n') == 'Friendship\n'
    assert solve('8 8 1 1 1\n') == 'Second\n'
    assert solve('15 14 32 65 28\n') == 'First\n'
    assert solve('894 197 325 232 902\n') == 'First\n'
    assert solve('1 2 8 8 5\n') == 'Friendship\n'
    assert solve('37 261 207 1 1000\n') == 'Friendship\n'
    assert solve('29 344 406 900 1\n') == 'Friendship\n'
    assert solve('1 2 8 9 8\n') == 'First\n'
    assert solve('2 9 8 8 9\n') == 'Friendship\n'
    assert solve('213 480 811 134 745\n') == 'First\n'
    assert solve('2 313 856 964 421\n') == 'Friendship\n'
    assert solve('1 10 2 6 10\n') == 'Friendship\n'
    assert solve('2 7 6 2 3\n') == 'Friendship\n'
    assert solve('637 324 69 612 998\n') == 'Second\n'
    assert solve('13 849 819 723 918\n') == 'Friendship\n'
    assert solve('9 5 7 8 7\n') == 'First\n'
    print('OK')

if __name__ == '__main__':
    main()
