import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 5 3\n') == '19\n'
    assert solve('1000000000 1 2019\n') == '500000001500000001\n'
    assert solve('100 100000 1\n') == '101\n'
    assert solve('6 4 5\n') == '10\n'
    assert solve('172165 93846 84\n') == '1735345812\n'
    assert solve('9978 99 98615\n') == '507929\n'
    assert solve('9909 95875 20\n') == '9910\n'
    assert solve('42651129 26190 16875\n') == '6737492081840\n'
    assert solve('5 8253 91700\n') == '6\n'
    assert solve('14712 8142 9912\n') == '21284\n'
    assert solve('98898 1040 98615\n') == '4761309\n'
    assert solve('79674 62280 77850\n') == '97070\n'
    assert solve('78139 77688 1161\n') == '108424\n'
    assert solve('110518 69352 81284\n') == '151686\n'
    assert solve('881706694 5710 56529\n') == '680741853146475\n'
    assert solve('863 99250 420\n') == '864\n'
    assert solve('9112063 50688 2640\n') == '78628667728\n'
    assert solve('236009692 89900 300\n') == '278502953469621\n'
    assert solve('16145755 64220 70642\n') == '20303198570\n'
    assert solve('997932 23910 14346\n') == '104545151\n'
    print('OK')

if __name__ == '__main__':
    main()
