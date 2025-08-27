import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '8\n'
    assert solve('10\n') == '1024\n'
    assert solve('35\n') == '33940307968\n'
    assert solve('0\n') == '1\n'
    assert solve('1\n') == '2\n'
    assert solve('2\n') == '4\n'
    assert solve('4\n') == '16\n'
    assert solve('5\n') == '32\n'
    assert solve('6\n') == '64\n'
    assert solve('7\n') == '128\n'
    assert solve('8\n') == '256\n'
    assert solve('9\n') == '512\n'
    assert solve('11\n') == '2048\n'
    assert solve('12\n') == '4096\n'
    assert solve('13\n') == '8092\n'
    assert solve('14\n') == '16184\n'
    assert solve('15\n') == '32368\n'
    assert solve('16\n') == '64736\n'
    assert solve('17\n') == '129472\n'
    assert solve('18\n') == '258944\n'
    print('OK')

if __name__ == '__main__':
    main()
