import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 7 3\n') == 'YES\n'
    assert solve('10 10 0\n') == 'YES\n'
    assert solve('1 -4 5\n') == 'NO\n'
    assert solve('0 60 50\n') == 'NO\n'
    assert solve('1 -4 -5\n') == 'YES\n'
    assert solve('0 1 0\n') == 'NO\n'
    assert solve('10 10 42\n') == 'YES\n'
    assert solve('-1000000000 1000000000 -1\n') == 'NO\n'
    assert solve('10 16 4\n') == 'NO\n'
    assert solve('-1000000000 1000000000 5\n') == 'YES\n'
    assert solve('1000000000 -1000000000 5\n') == 'NO\n'
    assert solve('1000000000 -1000000000 0\n') == 'NO\n'
    assert solve('1000000000 1000000000 0\n') == 'YES\n'
    assert solve('115078364 -899474523 -1\n') == 'YES\n'
    assert solve('-245436499 416383245 992\n') == 'YES\n'
    assert solve('-719636354 536952440 2\n') == 'YES\n'
    assert solve('-198350539 963391024 68337739\n') == 'YES\n'
    assert solve('-652811055 875986516 1091\n') == 'YES\n'
    assert solve('119057893 -516914539 -39748277\n') == 'YES\n'
    assert solve('989140430 731276607 -36837689\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
