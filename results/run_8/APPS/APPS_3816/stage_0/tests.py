import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1 1 2\n') == '4\n'
    assert solve('1 2 3 1\n') == '2\n'
    assert solve('10 2 1 7\n') == '0\n'
    assert solve('1 2 1 5\n') == '20\n'
    assert solve('10 15 17 10\n') == '281\n'
    assert solve('5 5 5 10000\n') == '41841675001\n'
    assert solve('5 7 30 100\n') == '71696\n'
    assert solve('5 5 5 300000\n') == '1125157500250001\n'
    assert solve('4 2 5 28\n') == '1893\n'
    assert solve('2 7 8 4\n') == '25\n'
    assert solve('85 50 17 89\n') == '68620\n'
    assert solve('17 28 19 5558\n') == '7396315389\n'
    assert solve('5276 8562 1074 8453\n') == '49093268246\n'
    assert solve('9133 7818 3682 82004\n') == '38306048676255\n'
    assert solve('81780 54799 231699 808\n') == '0\n'
    assert solve('53553 262850 271957 182759\n') == '834977070873802\n'
    assert solve('300000 300000 300000 300000\n') == '4500090000549998\n'
    assert solve('1 1 300000 300000\n') == '599999\n'
    assert solve('300000 300000 1 300000\n') == '2250045000350001\n'
    assert solve('300000 300000 1 24234\n') == '1186319275394\n'
    print('OK')

if __name__ == '__main__':
    main()
