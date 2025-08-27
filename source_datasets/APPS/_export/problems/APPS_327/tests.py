import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n') == '7\n'
    assert solve('6 6\n') == '7\n'
    assert solve('2 2\n') == '3\n'
    assert solve('1022 10\n') == '1023\n'
    assert solve('415853337373441 52\n') == '562949953421311\n'
    assert solve('75 12\n') == '127\n'
    assert solve('1000000000000000000 1000000000000000000\n') == '1152921504606846975\n'
    assert solve('1 1\n') == '1\n'
    assert solve('1000000000000000000 2\n') == '1152921504606846975\n'
    assert solve('49194939 22\n') == '67108863\n'
    assert solve('228104606 17\n') == '268435455\n'
    assert solve('817034381 7\n') == '1073741823\n'
    assert solve('700976748 4\n') == '1073741823\n'
    assert solve('879886415 9\n') == '1073741823\n'
    assert solve('18007336 10353515\n') == '33554431\n'
    assert solve('196917003 154783328\n') == '268435455\n'
    assert solve('785846777 496205300\n') == '1073741823\n'
    assert solve('964756444 503568330\n') == '1073741823\n'
    assert solve('848698811 317703059\n') == '1073741823\n'
    assert solve('676400020444788 1\n') == '676400020444788\n'
    print('OK')

if __name__ == '__main__':
    main()
