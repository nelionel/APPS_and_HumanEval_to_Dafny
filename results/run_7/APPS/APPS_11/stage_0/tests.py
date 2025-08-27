import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2 3 12 15\n') == '39\n'
    assert solve('20 2 3 3 5\n') == '51\n'
    assert solve('1 1 1 1 1\n') == '1\n'
    assert solve('1 2 2 2 2\n') == '0\n'
    assert solve('2 1 3 3 3\n') == '6\n'
    assert solve('3 1 1 3 3\n') == '9\n'
    assert solve('4 1 5 4 3\n') == '16\n'
    assert solve('8 8 1 1 1\n') == '8\n'
    assert solve('15 14 32 65 28\n') == '65\n'
    assert solve('894 197 325 232 902\n') == '2732\n'
    assert solve('8581 6058 3019 2151 4140\n') == '10431\n'
    assert solve('41764 97259 54586 18013 75415\n') == '0\n'
    assert solve('333625 453145 800800 907251 446081\n') == '0\n'
    assert solve('4394826 2233224 609367 3364334 898489\n') == '9653757\n'
    assert solve('13350712 76770926 61331309 8735000 9057368\n') == '0\n'
    assert solve('142098087 687355301 987788392 75187408 868856364\n') == '0\n'
    assert solve('1000000000 1 3 1000000000 999999999\n') == '1000000000000000000\n'
    assert solve('6 6 2 8 2\n') == '12\n'
    assert solve('500 8 4 4 5\n') == '625\n'
    assert solve('20 4 6 2 3\n') == '17\n'
    print('OK')

if __name__ == '__main__':
    main()
