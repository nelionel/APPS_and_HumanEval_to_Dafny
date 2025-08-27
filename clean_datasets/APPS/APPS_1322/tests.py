import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '19\n'
    assert solve('1\n') == '5\n'
    assert solve('3\n') == '69\n'
    assert solve('4\n') == '251\n'
    assert solve('5\n') == '923\n'
    assert solve('6\n') == '3431\n'
    assert solve('7\n') == '12869\n'
    assert solve('8\n') == '48619\n'
    assert solve('9\n') == '184755\n'
    assert solve('10\n') == '705431\n'
    assert solve('99\n') == '407336794\n'
    assert solve('999\n') == '72475737\n'
    assert solve('9999\n') == '703593269\n'
    assert solve('99999\n') == '879467332\n'
    assert solve('999999\n') == '192151599\n'
    assert solve('524287\n') == '295397547\n'
    assert solve('131071\n') == '920253602\n'
    assert solve('178481\n') == '845172388\n'
    assert solve('524288\n') == '250289717\n'
    assert solve('1000000\n') == '627314155\n'
    print('OK')

if __name__ == '__main__':
    main()
