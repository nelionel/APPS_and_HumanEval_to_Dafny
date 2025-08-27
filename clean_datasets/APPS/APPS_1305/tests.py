import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n25 25 50 50\n') == 'YES\n'
    assert solve('2\n25 100\n') == 'NO\n'
    assert solve('4\n50 50 25 25\n') == 'NO\n'
    assert solve('3\n25 50 100\n') == 'NO\n'
    assert solve('10\n25 25 25 25 25 25 25 25 25 25\n') == 'YES\n'
    assert solve('10\n50 50 50 50 50 50 50 50 50 50\n') == 'NO\n'
    assert solve('10\n100 100 100 100 100 100 100 100 100 100\n') == 'NO\n'
    assert solve('7\n25 25 25 25 50 100 50\n') == 'YES\n'
    assert solve('2\n25 25\n') == 'YES\n'
    assert solve('3\n50 100 100\n') == 'NO\n'
    assert solve('3\n25 50 50\n') == 'NO\n'
    assert solve('2\n50 25\n') == 'NO\n'
    assert solve('14\n25 25 25 25 25 25 25 50 50 50 100 100 100 100\n') == 'NO\n'
    assert solve('5\n25 25 25 100 100\n') == 'NO\n'
    assert solve('7\n25 50 25 50 25 50 100\n') == 'NO\n'
    assert solve('5\n25 50 25 50 100\n') == 'NO\n'
    assert solve('5\n25 25 50 50 50\n') == 'NO\n'
    assert solve('5\n25 25 50 100 50\n') == 'NO\n'
    assert solve('5\n25 25 50 50 100\n') == 'NO\n'
    assert solve('1\n50\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
