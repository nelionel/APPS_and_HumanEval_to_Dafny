import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2 1\n') == '6\n'
    assert solve('100 100 0\n') == '73074801\n'
    assert solve('60522 114575 7559\n') == '479519525\n'
    assert solve('1 1 0\n') == '1\n'
    assert solve('1 1 0\n') == '1\n'
    assert solve('1 200000 0\n') == '200000\n'
    assert solve('1 200000 0\n') == '200000\n'
    assert solve('200000 1 0\n') == '0\n'
    assert solve('200000 1 199999\n') == '1\n'
    assert solve('200000 200000 0\n') == '815343867\n'
    assert solve('200000 200000 199999\n') == '703273590\n'
    assert solve('179445 1 82056\n') == '0\n'
    assert solve('90081 1 327\n') == '0\n'
    assert solve('1775 4325 1181\n') == '680277091\n'
    assert solve('1932 5902 1863\n') == '797409009\n'
    assert solve('918 9211 664\n') == '465875322\n'
    assert solve('1868 16 179\n') == '188250558\n'
    assert solve('991 310 915\n') == '157554317\n'
    assert solve('1757 9218 1\n') == '915037119\n'
    assert solve('221 9080 86\n') == '689074621\n'
    print('OK')

if __name__ == '__main__':
    main()
