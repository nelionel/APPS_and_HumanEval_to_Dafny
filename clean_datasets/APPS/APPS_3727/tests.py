import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2 2 1\n') == 'YES\n0 1 0 1 2 3 2\n'
    assert solve('1 2 3 4\n') == 'NO\n'
    assert solve('2 2 2 3\n') == 'NO\n'
    assert solve('3436 3436 46563 46564\n') == 'NO\n'
    assert solve('15039 15038 34961 34961\n') == 'NO\n'
    assert solve('26 25 24 26\n') == 'NO\n'
    assert solve('67 66 33 34\n') == 'NO\n'
    assert solve('145 145 105 107\n') == 'NO\n'
    assert solve('211 209 91 91\n') == 'NO\n'
    assert solve('119 146 31 2\n') == 'NO\n'
    assert solve('197 280 249 164\n') == 'NO\n'
    assert solve('1 0 0 1\n') == 'NO\n'
    assert solve('0 0 1 2\n') == 'YES\n3 2 3\n'
    assert solve('1 0 0 0\n') == 'YES\n0\n'
    assert solve('104 182 94 18\n') == 'NO\n'
    assert solve('119 333 231 19\n') == 'NO\n'
    assert solve('0 1 1 1\n') == 'YES\n1 2 3\n'
    assert solve('1 1 0 0\n') == 'YES\n0 1\n'
    assert solve('0 1 1 0\n') == 'YES\n1 2\n'
    assert solve('0 0 1 1\n') == 'YES\n2 3\n'
    print('OK')

if __name__ == '__main__':
    main()
