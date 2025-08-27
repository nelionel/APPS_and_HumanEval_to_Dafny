import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 14\n') == '2\n'
    assert solve('10 123\n') == '3\n'
    assert solve('100000 1000000000\n') == '10000\n'
    assert solve('22 743\n') == '1\n'
    assert solve('26 695\n') == '5\n'
    assert solve('72 135\n') == '1\n'
    assert solve('33447 846767407\n') == '1\n'
    assert solve('3497 637445234\n') == '178\n'
    assert solve('7775 812998265\n') == '79201\n'
    assert solve('63982 169552300\n') == '2650\n'
    assert solve('68417 341263996\n') == '4988\n'
    assert solve('100000 73900000\n') == '739\n'
    assert solve('100000 921100000\n') == '9211\n'
    assert solve('100000 932262032\n') == '6362\n'
    assert solve('100000 377850484\n') == '2068\n'
    assert solve('100000 978285000\n') == '9625\n'
    assert solve('10 536870912\n') == '33554432\n'
    assert solve('100000 536870912\n') == '4096\n'
    assert solve('100000 986111280\n') == '9702\n'
    assert solve('100000 812987175\n') == '8085\n'
    print('OK')

if __name__ == '__main__':
    main()
