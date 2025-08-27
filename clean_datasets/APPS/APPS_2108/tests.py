import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 3\n2 2 2\n3 1\n5 4\n2 5\n') == 'YES\n112323\n'
    assert solve('5 9\n0 2 3\n1 2\n1 3\n1 5\n2 3\n2 4\n2 5\n3 4\n3 5\n4 5\n') == 'NO\n'
    assert solve('10 3\n3 4 3\n1 3\n3 7\n7 1\n') == 'NO\n'
    assert solve('5000 5\n1000 1000 3000\n4 11\n11 7\n7 127\n127 999\n999 4\n') == 'NO\n'
    assert solve('5000 1\n1000 0 4000\n444 789\n') == 'NO\n'
    assert solve('1 0\n1 0 0\n') == 'YES\n1\n'
    assert solve('1 0\n0 1 0\n') == 'YES\n2\n'
    print('OK')

if __name__ == '__main__':
    main()
