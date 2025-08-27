import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('35\n') == '17\n'
    assert solve('10000000000\n') == '91\n'
    assert solve('4394826\n') == '90\n'
    assert solve('96\n') == '24\n'
    assert solve('9999991\n') == '109\n'
    assert solve('999999999992\n') == '200\n'
    assert solve('290687942106\n') == '153\n'
    assert solve('1000000000000\n') == '109\n'
    assert solve('1\n') == '1\n'
    assert solve('8\n') == '8\n'
    assert solve('15\n') == '15\n'
    assert solve('894\n') == '39\n'
    assert solve('8581\n') == '49\n'
    assert solve('41764\n') == '58\n'
    assert solve('333625\n') == '67\n'
    assert solve('13350712\n') == '85\n'
    assert solve('142098087\n') == '111\n'
    assert solve('4536444302\n') == '116\n'
    assert solve('30892252868\n') == '143\n'
    assert solve('990\n') == '36\n'
    print('OK')

if __name__ == '__main__':
    main()
