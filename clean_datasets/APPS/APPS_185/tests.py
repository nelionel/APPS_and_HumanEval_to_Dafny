import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n') == '6\n'
    assert solve('4 2\n') == '13\n'
    assert solve('5 1\n') == '15\n'
    assert solve('64 49\n') == '207\n'
    assert solve('24 6\n') == '77\n'
    assert solve('91 39\n') == '311\n'
    assert solve('87 87\n') == '261\n'
    assert solve('72 36\n') == '251\n'
    assert solve('4237 4112\n') == '12836\n'
    assert solve('1815 1371\n') == '5889\n'
    assert solve('5000 1628\n') == '16627\n'
    assert solve('5000 3531\n') == '16469\n'
    assert solve('5000 2895\n') == '17105\n'
    assert solve('5000 539\n') == '15538\n'
    assert solve('5000 3576\n') == '16424\n'
    assert solve('3474 3427\n') == '10469\n'
    assert solve('3400 1203\n') == '11402\n'
    assert solve('4345 1015\n') == '14049\n'
    assert solve('2944 2468\n') == '9308\n'
    assert solve('2029 360\n') == '6446\n'
    print('OK')

if __name__ == '__main__':
    main()
