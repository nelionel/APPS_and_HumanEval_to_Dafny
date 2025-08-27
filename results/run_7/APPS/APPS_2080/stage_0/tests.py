import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n3\n4\n6\n') == '2\n3\n6\n'
    assert solve('10\n1\n2\n3\n4\n5\n6\n7\n8\n9\n10\n') == '0\n1\n2\n3\n4\n6\n7\n8\n10\n12\n'
    assert solve('1\n212055293\n') == '424069398\n'
    assert solve('1\n508427854\n') == '1016791932\n'
    assert solve('1\n398561321\n') == '797066176\n'
    assert solve('1\n322647200\n') == '645243594\n'
    assert solve('1\n827388716\n') == '1654696074\n'
    assert solve('1\n596007358\n') == '1191945664\n'
    print('OK')

if __name__ == '__main__':
    main()
