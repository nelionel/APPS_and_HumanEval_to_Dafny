import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 10 1 2 5\n') == '5.0000000000\n'
    assert solve('3 6 1 2 1\n') == '4.7142857143\n'
    assert solve('39 252 51 98 26\n') == '3.5344336938\n'
    assert solve('59 96 75 98 9\n') == '1.2315651330\n'
    assert solve('87 237 3 21 40\n') == '33.8571428571\n'
    assert solve('11 81 31 90 1\n') == '2.3331983806\n'
    assert solve('39 221 55 94 1\n') == '3.9608012268\n'
    assert solve('59 770 86 94 2\n') == '8.9269481589\n'
    assert solve('10000 1000000000 1 2 1\n') == '999925003.7498125093\n'
    assert solve('10000 1 999999999 1000000000 1\n') == '0.0000000010\n'
    assert solve('9102 808807765 95894 96529 2021\n') == '8423.2676366126\n'
    assert solve('87 422 7 90 3\n') == '49.2573051579\n'
    assert solve('15 563 38 51 5\n') == '13.4211211456\n'
    assert solve('39 407 62 63 2\n') == '6.5592662969\n'
    assert solve('18 518 99 100 4\n') == '5.2218163471\n'
    assert solve('8367 515267305 49370 57124 723\n') == '10310.3492287628\n'
    assert solve('6592 724149457 54877 85492 6302\n') == '10543.9213545882\n'
    assert solve('8811 929128198 57528 84457 6629\n') == '13306.2878107183\n'
    assert solve('8861 990217735 49933 64765 6526\n') == '17403.1926037323\n'
    assert solve('9538 765513348 52584 86675 8268\n') == '11295.6497404812\n'
    print('OK')

if __name__ == '__main__':
    main()
