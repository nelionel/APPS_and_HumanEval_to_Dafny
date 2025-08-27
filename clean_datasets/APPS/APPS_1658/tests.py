import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n1 2 3\n') == '8\n'
    assert solve('10 100000\n1 2 3 4 5 6 7 8 9 10\n') == '334171350\n'
    assert solve('2 100\n1 2\n') == '252403355\n'
    assert solve('10 100000\n1 1 2 2 3 3 4 4 5 5\n') == '475936186\n'
    assert solve('5 100000\n1 1 1 1 1\n') == '943217271\n'
    assert solve('1 0\n1\n') == '1\n'
    assert solve('2 1\n1 1\n') == '3\n'
    assert solve('2 1\n2 2\n') == '1\n'
    assert solve('86 95031\n1 1 2 1 1 2 1 1 1 1 2 2 2 1 1 1 2 2 1 2 1 1 1 2 1 1 1 1 1 2 2 1 1 1 2 1 1 2 2 1 1 1 2 2 2 2 1 1 1 2 2 2 2 2 1 1 2 1 2 1 2 2 1 2 2 1 1 2 1 1 1 1 1 2 1 2 2 1 1 1 1 2 2 2 2 1\n') == '1000000006\n'
    assert solve('97 78153\n2 2 1 2 2 2 2 2 2 1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 1 2 2 2 2 2 2 2 2 2 2 2 2 2 1 2 2 2 1 2 2 2 2 2 2 2 2 2 2 1 2 2 2 2 2 2 2 1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 2\n') == '0\n'
    assert solve('39 93585\n2 2 2 2 2 2 3 2 2 2 2 2 2 2 2 3 2 2 2 2 2 1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2\n') == '1000000006\n'
    assert solve('73 80734\n2 2 2 2 2 2 2 2 2 1 2 2 2 2 2 2 1 2 2 2 2 2 2 2 2 2 1 2 2 2 2 2 2 2 2 1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 2 3 2 2 2 2 2 2 2 3 2 2 2 2 2 2 2\n') == '1000000006\n'
    assert solve('41 26406\n3 3 2 3 3 2 1 3 3 2 2 2 2 2 3 3 2 3 2 2 3 3 3 2 2 2 2 2 2 3 3 2 1 3 2 3 3 2 3 3 3\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
