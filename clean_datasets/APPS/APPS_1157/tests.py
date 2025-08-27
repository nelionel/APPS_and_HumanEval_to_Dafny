import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n5 -3 3 -1 1\n') == '8 7\n'
    assert solve('10\n4 2 -4 3 1 2 -4 3 2 3\n') == '28 27\n'
    assert solve('5\n-1 -2 -3 -4 -5\n') == '9 6\n'
    assert solve('1\n1761402\n') == '0 1\n'
    assert solve('1\n1\n') == '0 1\n'
    assert solve('1\n-648613522\n') == '1 0\n'
    assert solve('2\n-837247075 -925321573\n') == '2 1\n'
    assert solve('2\n1 -42205445\n') == '2 1\n'
    assert solve('2\n1 1\n') == '0 3\n'
    assert solve('2\n-703630698 870277542\n') == '2 1\n'
    assert solve('2\n1 753393670\n') == '0 3\n'
    assert solve('2\n665876657 284761489\n') == '0 3\n'
    assert solve('10\n-27433367 -21216390 1 303383863 -799030648 -1 160141051 -1 -342089574 -215298491\n') == '28 27\n'
    assert solve('2\n1000000000 -1000000000\n') == '2 1\n'
    assert solve('5\n1 1 1 1 1\n') == '0 15\n'
    assert solve('3\n1 1000000000 -1\n') == '3 3\n'
    assert solve('3\n-1000000000 2 -2\n') == '4 2\n'
    assert solve('1\n-11\n') == '1 0\n'
    assert solve('2\n-1 1\n') == '2 1\n'
    assert solve('2\n3 -1\n') == '2 1\n'
    print('OK')

if __name__ == '__main__':
    main()
