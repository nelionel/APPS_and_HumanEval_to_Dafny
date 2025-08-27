import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2\n1 1 2 2 4\n') == '4'
    assert solve('3 1\n1 1 1\n') == '1'
    assert solve('10 3\n1 2 6 2 3 6 9 18 3 9\n') == '6'
    assert solve('20 2\n1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20\n') == '5'
    assert solve('5 3\n5 15 15 15 45\n') == '3'
    assert solve('7 1\n1 2 1 2 1 2 1\n') == '5'
    assert solve('10 10\n1 10 100 1000 10000 100000 1000000 10000000 100000000 1000000000\n') == '8'
    assert solve('30 4096\n1 2 4 8 16 32 64 128 256 512 1024 2048 4096 8192 16384 32768 65536 131072 262144 524288 1048576 2097152 4194304 8388608 16777216 33554432 67108864 134217728 268435456 536870912\n') == '6'
    assert solve('3 17\n2 34 578\n') == '1'
    assert solve('12 2\n1 2 1 2 1 2 1 2 1 2 1 2\n') == '0'
    assert solve('10 5\n-100 -100 -500 -100 -500 -2500 -500 -100 -500 -2500\n') == '17'
    assert solve('3 10000\n10 100000 1000000000\n') == '1'
    assert solve('3 200000\n999999998 999999999 1000000000\n') == '0'
    assert solve('15 2\n1 1 1 1 1 2 2 2 2 2 4 4 4 4 4\n') == '125'
    assert solve('10 2\n1 2 3 4 5 6 7 8 9 10\n') == '2'
    assert solve('10 1\n8 6 1 7 9 3 5 2 10 4\n') == '0'
    assert solve('3 110000\n1 110000 -784901888\n') == '0'
    assert solve('9 187000\n1 187000 609261632 1 187000 609261632 1 187000 609261632\n') == '0'
    assert solve('3 2\n1 3 6\n') == '0'
    assert solve('3 2\n2 3 6\n') == '0'
    print('OK')

if __name__ == '__main__':
    main()
