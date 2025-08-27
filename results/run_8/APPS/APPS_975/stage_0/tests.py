import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n123\n321\n') == '0\n2\n'
    assert solve('2\n88\n00\n') == '2\n0\n'
    assert solve('1\n4\n5\n') == '0\n1\n'
    assert solve('1\n8\n7\n') == '1\n0\n'
    assert solve('2\n55\n55\n') == '0\n0\n'
    assert solve('3\n534\n432\n') == '1\n1\n'
    assert solve('3\n486\n024\n') == '2\n0\n'
    assert solve('5\n22222\n22222\n') == '0\n0\n'
    assert solve('5\n72471\n05604\n') == '2\n3\n'
    assert solve('5\n72471\n72471\n') == '0\n3\n'
    assert solve('5\n72471\n41772\n') == '0\n3\n'
    assert solve('8\n99999999\n99999999\n') == '0\n0\n'
    assert solve('8\n01234567\n01234567\n') == '0\n7\n'
    assert solve('8\n07070707\n76543210\n') == '3\n4\n'
    assert solve('8\n88888888\n98769876\n') == '4\n2\n'
    assert solve('8\n23456789\n01234567\n') == '2\n5\n'
    assert solve('5\n11222\n22111\n') == '1\n2\n'
    assert solve('9\n777777777\n777777777\n') == '0\n0\n'
    assert solve('9\n353589343\n280419388\n') == '3\n5\n'
    assert solve('10\n8104381743\n8104381743\n') == '0\n8\n'
    print('OK')

if __name__ == '__main__':
    main()
