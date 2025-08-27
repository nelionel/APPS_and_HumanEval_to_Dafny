import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 4\n') == '4\n'
    assert solve('5 3\n') == '5\n'
    assert solve('1 1\n') == '1\n'
    assert solve('1 2\n') == '2\n'
    assert solve('2 1\n') == '2\n'
    assert solve('1000000000 1\n') == '500000001\n'
    assert solve('1 1000000000\n') == '500000001\n'
    assert solve('1000000000 1000000000\n') == '1999936805\n'
    assert solve('49464524 956817411\n') == '1006177186\n'
    assert solve('917980664 839933539\n') == '1757835091\n'
    assert solve('491529509 18016963\n') == '509460797\n'
    assert solve('65078353 196100387\n') == '261146454\n'
    assert solve('933594493 374183811\n') == '1307707417\n'
    assert solve('1000000000 956817411\n') == '1956733985\n'
    assert solve('1000000000 839933539\n') == '1839852485\n'
    assert solve('1000000000 18016963\n') == '1017851489\n'
    assert solve('1 122878623\n') == '61439312\n'
    assert solve('1 300962047\n') == '150481024\n'
    assert solve('1 479045471\n') == '239522736\n'
    assert solve('956817411 1000000000\n') == '1956733985\n'
    print('OK')

if __name__ == '__main__':
    main()
