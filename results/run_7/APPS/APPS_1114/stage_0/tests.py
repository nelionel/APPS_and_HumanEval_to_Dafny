import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n3 2 1\n1 2 3\n') == 'Possible\n3 2 1 \n'
    assert solve('3 3\n1 1 1\n1 1 1\n') == 'Ambiguity\n'
    assert solve('3 3\n1 2 1\n3 3 3\n') == 'Impossible\n'
    assert solve('2 100\n2 1\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2\n') == 'Possible\n2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 \n'
    assert solve('5 6\n5 2 4 3 5\n1 2 3 4 4 5\n') == 'Impossible\n'
    assert solve('7 10\n1 2 2 1 3 7 5\n1 2 1 2 3 7 5 4 4 4\n') == 'Impossible\n'
    assert solve('1 1\n1\n1\n') == 'Possible\n1 \n'
    assert solve('1 10\n1\n1 1 1 1 1 1 1 1 1 1\n') == 'Possible\n1 1 1 1 1 1 1 1 1 1 \n'
    assert solve('10 1\n1 2 3 4 5 6 1 8 9 10\n7\n') == 'Impossible\n'
    assert solve('3 3\n2 2 2\n2 3 3\n') == 'Impossible\n'
    assert solve('4 4\n1 1 1 4\n1 1 1 3\n') == 'Impossible\n'
    assert solve('3 3\n1 1 2\n1 2 3\n') == 'Impossible\n'
    assert solve('3 3\n2 2 1\n2 3 1\n') == 'Impossible\n'
    assert solve('3 2\n1 1 3\n1 2\n') == 'Impossible\n'
    assert solve('3 3\n1 1 1\n1 2 2\n') == 'Impossible\n'
    assert solve('3 1\n1 1 2\n2\n') == 'Possible\n3 \n'
    assert solve('3 3\n1 1 1\n1 1 2\n') == 'Impossible\n'
    assert solve('5 5\n1 1 5 5 5\n1 2 3 4 5\n') == 'Impossible\n'
    assert solve('2 2\n1 1\n1 2\n') == 'Impossible\n'
    assert solve('3 3\n1 1 2\n1 1 3\n') == 'Impossible\n'
    print('OK')

if __name__ == '__main__':
    main()
