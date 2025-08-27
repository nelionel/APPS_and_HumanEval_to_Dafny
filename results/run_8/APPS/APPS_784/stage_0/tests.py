import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 162\n') == 'YES\n5\n2 4 8 81 162 \n'
    assert solve('4 42\n') == 'NO\n'
    assert solve('100 40021\n') == 'YES\n5\n100 200 2001 4002 40021 \n'
    assert solve('1 111111111\n') == 'YES\n9\n1 11 111 1111 11111 111111 1111111 11111111 111111111 \n'
    assert solve('1 1000000000\n') == 'NO\n'
    assert solve('999999999 1000000000\n') == 'NO\n'
    assert solve('1 2\n') == 'YES\n2\n1 2 \n'
    assert solve('1 536870912\n') == 'YES\n30\n1 2 4 8 16 32 64 128 256 512 1024 2048 4096 8192 16384 32768 65536 131072 262144 524288 1048576 2097152 4194304 8388608 16777216 33554432 67108864 134217728 268435456 536870912 \n'
    assert solve('11111 11111111\n') == 'YES\n4\n11111 111111 1111111 11111111 \n'
    assert solve('59139 946224\n') == 'YES\n5\n59139 118278 236556 473112 946224 \n'
    assert solve('9859 19718\n') == 'YES\n2\n9859 19718 \n'
    assert solve('25987 51974222\n') == 'YES\n5\n25987 259871 2598711 25987111 51974222 \n'
    assert solve('9411 188222222\n') == 'YES\n6\n9411 94111 941111 9411111 94111111 188222222 \n'
    assert solve('25539 510782222\n') == 'YES\n6\n25539 255391 2553911 25539111 255391111 510782222 \n'
    assert solve('76259 610072\n') == 'YES\n4\n76259 152518 305036 610072 \n'
    assert solve('92387 184774\n') == 'YES\n2\n92387 184774 \n'
    assert solve('8515 85151111\n') == 'YES\n5\n8515 85151 851511 8515111 85151111 \n'
    assert solve('91939 9193911\n') == 'YES\n3\n91939 919391 9193911 \n'
    assert solve('30518 610361\n') == 'YES\n3\n30518 61036 610361 \n'
    assert solve('46646 373168844\n') == 'YES\n7\n46646 466461 932922 9329221 93292211 186584422 373168844 \n'
    print('OK')

if __name__ == '__main__':
    main()
