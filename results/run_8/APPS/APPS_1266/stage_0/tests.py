import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n4 2\nR 1 1\nB 1 5\n') == 'YES\n'
    assert solve('2\n4 2\nR 3 3\nB 1 5\n') == 'NO\n'
    assert solve('5\n-1 1\nR -10 10\nQ -9 9\nQ -2 -8\nB -6 10\nB -10 1\n') == 'YES\n'
    assert solve('20\n-321 454\nQ 967 -89\nR -811 454\nQ -404 454\nR -734 454\nQ -804 454\nQ -316 77\nQ -802 454\nB -499 454\nQ 401 -663\nQ -601 454\nQ -974 454\nB 710 298\nB -917 454\nB -555 -542\nQ -337 950\nR 501 40\nR 355 310\nB 657 -374\nR -860 454\nR 839 -10\n') == 'YES\n'
    assert solve('3\n-1000000000 -1000000000\nB 1000000000 -1000000000\nB -1000000000 1000000000\nB 1000000000 1000000000\n') == 'YES\n'
    assert solve('4\n1000000000 -1000000000\nB -1000000000 -1000000000\nB -1000000000 1000000000\nB 1000000000 1000000000\nR 0 0\n') == 'NO\n'
    assert solve('5\n-1000000000 1000000000\nR -1000000000 -1000000000\nB 1000000000 -1000000000\nR 1000000000 1000000000\nB -1000000000 0\nB 0 1000000000\n') == 'YES\n'
    assert solve('6\n-1000000000 1000000000\nR -1000000000 -1000000000\nB 1000000000 -1000000000\nR 1000000000 1000000000\nB -1000000000 0\nB 0 1000000000\nQ 0 0\n') == 'YES\n'
    assert solve('5\n1000000000 1000000000\nQ -1000000000 -1000000000\nQ -1000000000 1000000000\nQ 1000000000 -1000000000\nB 1000000000 0\nB 0 1000000000\n') == 'YES\n'
    assert solve('6\n1000000000 1000000000\nQ -1000000000 -1000000000\nQ -1000000000 1000000000\nQ 1000000000 -1000000000\nB 1000000000 0\nB 0 1000000000\nR 0 0\n') == 'NO\n'
    assert solve('6\n-1000000000 -1000000000\nB 1000000000 1000000000\nR 0 0\nQ 2 2\nR 4851521 8054854\nR -1000000000 1000000000\nB -1000000000 379\n') == 'NO\n'
    assert solve('4\n0 0\nB 0 1\nB -1 0\nR 1 1\nQ -1 -1\n') == 'YES\n'
    assert solve('3\n0 0\nR -1 -1\nR 1 -1\nB 0 1\n') == 'NO\n'
    assert solve('2\n0 0\nR 0 2\nB 0 1\n') == 'NO\n'
    assert solve('2\n5 5\nR 7 5\nB 6 5\n') == 'NO\n'
    assert solve('2\n1 1\nR 1 3\nB 1 2\n') == 'NO\n'
    assert solve('2\n0 0\nB 1 0\nR -2 0\n') == 'YES\n'
    assert solve('2\n4 2\nB 1 5\nR 3 3\n') == 'NO\n'
    assert solve('1\n0 0\nB 1 -1\n') == 'YES\n'
    assert solve('2\n0 0\nB 2 2\nR 1 1\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
