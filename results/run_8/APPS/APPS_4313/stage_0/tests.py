import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n10 2 5\n6 3 4\n') == '5\n'
    assert solve('4\n13 21 6 19\n11 30 6 15\n') == '6\n'
    assert solve('1\n1\n50\n') == '0\n'
    assert solve('2\n45 22\n25 26\n') == '20\n'
    assert solve('1\n29\n47\n') == '0\n'
    assert solve('20\n16 40 13 43 49 41 10 5 18 31 30 7 18 34 28 26 5 21 30 22\n2 25 25 32 34 17 6 32 2 28 37 7 39 18 11 29 6 40 18 18\n') == '151\n'
    assert solve('11\n17 50 24 41 4 35 34 15 2 21 45\n18 49 25 42 5 36 35 14 1 22 46\n') == '3\n'
    assert solve('20\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50\n') == '0\n'
    assert solve('20\n44 26 30 4 29 13 34 2 36 1 49 15 40 45 42 33 21 48 43 6\n32 15 29 3 11 12 29 1 18 1 44 15 34 13 38 11 18 13 19 1\n') == '204\n'
    assert solve('20\n14 45 40 37 6 20 19 18 5 16 4 11 47 27 24 13 41 9 38 44\n43 50 46 40 29 47 45 46 45 33 12 35 48 44 31 20 42 40 47 48\n') == '0\n'
    assert solve('20\n50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50\n50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50\n') == '0\n'
    assert solve('20\n50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '980\n'
    print('OK')

if __name__ == '__main__':
    main()
