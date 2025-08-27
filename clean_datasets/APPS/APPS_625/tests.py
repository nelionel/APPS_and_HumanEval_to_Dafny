import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n') == '2\n'
    assert solve('5\n') == '-3\n'
    assert solve('1000000000\n') == '500000000\n'
    assert solve('1000000001\n') == '-500000001\n'
    assert solve('1000000000000000\n') == '500000000000000\n'
    assert solve('100\n') == '50\n'
    assert solve('101\n') == '-51\n'
    assert solve('102\n') == '51\n'
    assert solve('103\n') == '-52\n'
    assert solve('104\n') == '52\n'
    assert solve('105\n') == '-53\n'
    assert solve('106\n') == '53\n'
    assert solve('107\n') == '-54\n'
    assert solve('108\n') == '54\n'
    assert solve('109\n') == '-55\n'
    assert solve('208170109961052\n') == '104085054980526\n'
    assert solve('46017661651072\n') == '23008830825536\n'
    assert solve('4018154546667\n') == '-2009077273334\n'
    assert solve('288565475053\n') == '-144282737527\n'
    assert solve('3052460231\n') == '-1526230116\n'
    print('OK')

if __name__ == '__main__':
    main()
