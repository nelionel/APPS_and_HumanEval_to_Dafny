import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('ABA\n') == 'NO\n'
    assert solve('BACFAB\n') == 'YES\n'
    assert solve('AXBYBXA\n') == 'NO\n'
    assert solve('ABABAB\n') == 'YES\n'
    assert solve('BBBBBBBBBB\n') == 'NO\n'
    assert solve('ABBA\n') == 'YES\n'
    assert solve('ABAXXXAB\n') == 'YES\n'
    assert solve('TESTABAXXABTEST\n') == 'YES\n'
    assert solve('A\n') == 'NO\n'
    assert solve('B\n') == 'NO\n'
    assert solve('X\n') == 'NO\n'
    assert solve('BA\n') == 'NO\n'
    assert solve('AB\n') == 'NO\n'
    assert solve('AA\n') == 'NO\n'
    assert solve('BB\n') == 'NO\n'
    assert solve('BAB\n') == 'NO\n'
    assert solve('AAB\n') == 'NO\n'
    assert solve('BAA\n') == 'NO\n'
    assert solve('ABB\n') == 'NO\n'
    assert solve('BBA\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
