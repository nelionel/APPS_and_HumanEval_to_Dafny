import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n') == '2\n'
    assert solve('2 3\n') == '18\n'
    assert solve('141421 356237\n') == '881613484\n'
    assert solve('1 1\n') == '0\n'
    assert solve('1 500000\n') == '999498257\n'
    assert solve('1 260522\n') == '871451493\n'
    assert solve('1 414575\n') == '872014853\n'
    assert solve('500000 500000\n') == '869509376\n'
    assert solve('436426 479445\n') == '710501305\n'
    assert solve('148772 190081\n') == '685499830\n'
    assert solve('190629 433447\n') == '627318091\n'
    assert solve('47202 203497\n') == '374125316\n'
    print('OK')

if __name__ == '__main__':
    main()
