import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == 'NO\n'
    assert solve('1\n') == 'YES\n'
    assert solve('5\n') == 'YES\n3 5\n3 4\n4 5\n1 3\n2 4\n2 3\n1 4\n1 5\n1 2\n2 5\n'
    assert solve('6\n') == 'NO\n'
    assert solve('7\n') == 'NO\n'
    assert solve('8\n') == 'YES\n3 4\n1 3\n2 4\n2 3\n1 4\n1 2\n7 8\n5 7\n6 8\n6 7\n5 8\n5 6\n4 7\n3 7\n4 6\n1 6\n2 8\n3 8\n2 7\n2 6\n4 5\n4 8\n1 7\n1 8\n3 5\n3 6\n2 5\n1 5\n'
    assert solve('10\n') == 'NO\n'
    assert solve('766\n') == 'NO\n'
    assert solve('555\n') == 'NO\n'
    assert solve('999\n') == 'NO\n'
    assert solve('150\n') == 'NO\n'
    assert solve('899\n') == 'NO\n'
    assert solve('111\n') == 'NO\n'
    assert solve('2\n') == 'NO\n'
    assert solve('22\n') == 'NO\n'
    assert solve('695\n') == 'NO\n'
    assert solve('406\n') == 'NO\n'
    assert solve('219\n') == 'NO\n'
    assert solve('974\n') == 'NO\n'
    assert solve('431\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
