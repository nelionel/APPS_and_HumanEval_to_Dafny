import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0 0 5 5\n3 2\n-1 -1\n-1 0\n') == '3.729935587093555327\n'
    assert solve('0 0 0 1000\n100 1000\n-50 0\n50 0\n') == '11.547005383792516398\n'
    assert solve('0 0 0 1000\n100 5\n0 -50\n0 50\n') == '10\n'
    assert solve('0 1000 0 0\n50 10\n-49 0\n49 0\n') == '20\n'
    assert solve('0 1000 0 0\n50 10\n0 -48\n0 -49\n') == '10.202020202020200657\n'
    assert solve('0 0 0 -5000\n100 20\n-50 0\n50 0\n') == '50.262613427796381416\n'
    assert solve('0 0 0 -350\n55 5\n0 -50\n0 50\n') == '3.3333333333333330373\n'
    assert solve('0 -1000 0 0\n11 10\n-10 0\n10 0\n') == '146.8240957550254393\n'
    assert solve('0 -1000 0 0\n22 10\n0 -12\n0 -10\n') == '85\n'
    assert solve('0 7834 -1 902\n432 43\n22 22\n-22 -22\n') == '16.930588983107490719\n'
    assert solve('0 -10000 -10000 0\n1 777\n0 0\n0 0\n') == '14142.13562373095192\n'
    assert solve('0 0 0 750\n25 30\n0 -1\n0 24\n') == '30.612244897959186574\n'
    assert solve('-10000 10000 10000 10000\n2 1000\n0 -1\n-1 0\n') == '19013.151067740152939\n'
    assert solve('-1 -1 1 1\n1 1\n0 0\n0 0\n') == '2.8284271247461898469\n'
    assert solve('1 1 0 0\n2 1\n0 1\n0 1\n') == '1.2152504370215302387\n'
    assert solve('-1 -1 0 0\n2 1\n-1 0\n0 -1\n') == '1.1547005383792514621\n'
    assert solve('-1 -1 1 1\n2 1\n-1 0\n0 -1\n') == '2.1892547876100074689\n'
    assert solve('-1 -1 2 2\n5 1\n-2 -1\n-1 -2\n') == '1.4770329614269006591\n'
    assert solve('-5393 -8779 7669 9721\n613 13\n-313 -37\n-23 -257\n') == '57.962085855983815463\n'
    assert solve('10000 10000 -10000 -10000\n1 999\n0 0\n0 0\n') == '28284.27124746190384\n'
    print('OK')

if __name__ == '__main__':
    main()
