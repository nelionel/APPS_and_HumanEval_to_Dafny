import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n') == 'YES\n'
    assert solve('6\n') == 'NO\n'
    assert solve('1\n') == 'NO\n'
    assert solve('2\n') == 'NO\n'
    assert solve('3\n') == 'YES\n'
    assert solve('4\n') == 'NO\n'
    assert solve('7\n') == 'YES\n'
    assert solve('8\n') == 'NO\n'
    assert solve('9\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
