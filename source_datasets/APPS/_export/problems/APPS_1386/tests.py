import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n') == '16\n'
    assert solve('2 4\n') == '64\n'
    assert solve('20 10\n') == '75497471\n'
    assert solve('1000 1000\n') == '708964705\n'
    assert solve('1 1000\n') == '46452554\n'
    assert solve('1000 122\n') == '712990290\n'
    assert solve('1 2\n') == '8\n'
    assert solve('1 1\n') == '4\n'
    assert solve('2 1\n') == '8\n'
    assert solve('15 22\n') == '679477111\n'
    assert solve('2 3\n') == '32\n'
    assert solve('2 5\n') == '128\n'
    assert solve('432 333\n') == '726933080\n'
    assert solve('17 23\n') == '444595123\n'
    assert solve('843 134\n') == '230806096\n'
    assert solve('912 584\n') == '626052968\n'
    assert solve('88 88\n') == '412395273\n'
    assert solve('3 16\n') == '524288\n'
    print('OK')

if __name__ == '__main__':
    main()
