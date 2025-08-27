import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2\n1 4\n5 2\n') == '2\n'
    assert solve('3 3\n1 2\n2 3\n1 3\n') == '0\n'
    assert solve('3 2\n3 1\n3 2\n') == '1\n'
    assert solve('2 0\n') == '1\n'
    assert solve('2 1\n1 2\n') == '1\n'
    assert solve('3 0\n') == '2\n'
    assert solve('3 1\n1 2\n') == '1\n'
    assert solve('3 1\n1 3\n') == '2\n'
    assert solve('100000 0\n') == '99999\n'
    assert solve('4 2\n1 2\n3 4\n') == '0\n'
    assert solve('3 1\n2 3\n') == '1\n'
    assert solve('3 2\n1 2\n1 3\n') == '1\n'
    assert solve('3 2\n1 2\n2 3\n') == '0\n'
    assert solve('4 0\n') == '3\n'
    assert solve('100000 1\n100000 1\n') == '99999\n'
    assert solve('100000 1\n26711 97965\n') == '71254\n'
    assert solve('100000 10\n99562 479\n643 99684\n593 99867\n99529 175\n99738 616\n99523 766\n99503 121\n99784 158\n199 99199\n15 99849\n') == '98433\n'
    assert solve('10 10\n8 3\n2 8\n3 7\n3 9\n9 4\n7 2\n1 8\n1 9\n10 2\n10 1\n') == '3\n'
    assert solve('55 1\n55 1\n') == '54\n'
    assert solve('4 2\n1 4\n3 2\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
