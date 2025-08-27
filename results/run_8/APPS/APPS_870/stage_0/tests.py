import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 6 2 2\n') == '1.000000\n'
    assert solve('1 9 1 2\n') == '2.666667\n'
    assert solve('1 10000 1 1\n') == '4999.500000\n'
    assert solve('9999 10000 10000 10000\n') == '0.000050\n'
    assert solve('1023 2340 1029 3021\n') == '0.325185\n'
    assert solve('2173 2176 10000 9989\n') == '0.000150\n'
    assert solve('1 2 123 1\n') == '0.008065\n'
    assert solve('123 1242 12 312\n') == '3.453704\n'
    assert solve('2 9997 3 12\n') == '666.333333\n'
    assert solve('1 10000 10000 10000\n') == '0.499950\n'
    assert solve('3274 4728 888 4578\n') == '0.266008\n'
    assert solve('4600 9696 5634 8248\n') == '0.367094\n'
    assert solve('2255 7902 8891 429\n') == '0.605901\n'
    assert solve('6745 9881 2149 9907\n') == '0.260119\n'
    assert solve('4400 8021 6895 2089\n') == '0.403050\n'
    assert solve('5726 9082 7448 3054\n') == '0.319558\n'
    assert solve('3381 9769 4898 2532\n') == '0.859758\n'
    assert solve('1036 6259 5451 4713\n') == '0.513872\n'
    assert solve('5526 6455 197 4191\n') == '0.211714\n'
    assert solve('1196 4082 4071 9971\n') == '0.205526\n'
    print('OK')

if __name__ == '__main__':
    main()
