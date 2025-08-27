import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1\n') == 'Valera\n'
    assert solve('7 6\n') == 'Vladik\n'
    assert solve('25 38\n') == 'Vladik\n'
    assert solve('8311 2468\n') == 'Valera\n'
    assert solve('250708 857756\n') == 'Vladik\n'
    assert solve('957985574 24997558\n') == 'Valera\n'
    assert solve('999963734 999994456\n') == 'Vladik\n'
    assert solve('1000000000 1000000000\n') == 'Vladik\n'
    assert solve('946 879\n') == 'Valera\n'
    assert solve('10819 45238\n') == 'Vladik\n'
    assert solve('101357 236928\n') == 'Vladik\n'
    assert solve('1033090 7376359\n') == 'Vladik\n'
    assert solve('9754309 9525494\n') == 'Valera\n'
    assert solve('90706344 99960537\n') == 'Vladik\n'
    assert solve('965161805 908862070\n') == 'Valera\n'
    assert solve('9 11\n') == 'Valera\n'
    assert solve('3 2\n') == 'Vladik\n'
    assert solve('6 6\n') == 'Vladik\n'
    assert solve('4 4\n') == 'Valera\n'
    assert solve('5 5\n') == 'Valera\n'
    print('OK')

if __name__ == '__main__':
    main()
