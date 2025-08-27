import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n0 0\n0 0\n0 0\n') == 'NIE\n'
    assert solve('2 3\n7 7 7\n7 7 10\n') == 'TAK\n1 3 \n'
    assert solve('1 1\n706\n') == 'TAK\n1 \n'
    assert solve('1 1\n0\n') == 'NIE\n'
    assert solve('1 1\n20\n') == 'TAK\n1 \n'
    assert solve('1 2\n0 682\n') == 'TAK\n2 \n'
    assert solve('2 1\n287\n287\n') == 'NIE\n'
    assert solve('2 1\n287\n341\n') == 'TAK\n1 1 \n'
    assert solve('2 2\n383 383\n383 665\n') == 'TAK\n1 2 \n'
    assert solve('2 2\n383 383\n383 383\n') == 'NIE\n'
    assert solve('2 2\n383 129\n66 592\n') == 'TAK\n1 1 \n'
    assert solve('1 249\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 67 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n') == 'TAK\n127 \n'
    assert solve('1 249\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n') == 'NIE\n'
    assert solve('2 2\n8 9\n8 8\n') == 'TAK\n2 1 \n'
    assert solve('4 3\n1 1 1\n2 2 2\n4 3 3\n7 7 7\n') == 'TAK\n1 1 2 1 \n'
    assert solve('2 2\n5 7\n7 7\n') == 'TAK\n1 1 \n'
    assert solve('3 2\n0 1\n1 0\n0 0\n') == 'TAK\n1 1 1 \n'
    assert solve('2 2\n0 0\n1 1\n') == 'TAK\n1 1 \n'
    assert solve('3 3\n1 2 3\n1 2 3\n0 0 0\n') == 'TAK\n2 1 1 \n'
    assert solve('2 1\n1\n0\n') == 'TAK\n1 1 \n'
    print('OK')

if __name__ == '__main__':
    main()
