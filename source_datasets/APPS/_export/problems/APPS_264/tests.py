import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n') == '128\n'
    assert solve('1000000 1000000\n') == '233176135\n'
    assert solve('1000000 500000\n') == '211837745\n'
    assert solve('1 1\n') == '2\n'
    assert solve('10 1\n') == '20\n'
    assert solve('285042 201091\n') == '348727840\n'
    assert solve('896437 604720\n') == '531995995\n'
    assert solve('284114 73851\n') == '935093233\n'
    assert solve('541826 316395\n') == '365726326\n'
    assert solve('353093 96536\n') == '708633906\n'
    assert solve('540898 158491\n') == '698076231\n'
    assert solve('858309 773589\n') == '875072331\n'
    assert solve('56322 42432\n') == '905316418\n'
    assert solve('461466 56468\n') == '616418222\n'
    assert solve('29102 1503\n') == '211174820\n'
    assert solve('42800 41731\n') == '178922948\n'
    assert solve('235175 92933\n') == '704139178\n'
    assert solve('921643 744360\n') == '959987426\n'
    assert solve('619924 583916\n') == '765568563\n'
    assert solve('43657 852\n') == '898633472\n'
    print('OK')

if __name__ == '__main__':
    main()
