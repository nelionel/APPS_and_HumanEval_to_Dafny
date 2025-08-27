import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\n') == '6\n'
    assert solve('1 10\n') == '10\n'
    assert solve('6 3\n') == '75\n'
    assert solve('1000000000 1000000000\n') == '875699961\n'
    assert solve('1 1\n') == '1\n'
    assert solve('1 1000000000\n') == '1000000000\n'
    assert solve('1000000000 1\n') == '1\n'
    assert solve('1 660938501\n') == '660938501\n'
    assert solve('2 61108425\n') == '61108425\n'
    assert solve('3 563031691\n') == '427796732\n'
    assert solve('4 989494029\n') == '156433689\n'
    assert solve('1000000000 146388030\n') == '329875629\n'
    assert solve('1000000000 121963892\n') == '419967204\n'
    assert solve('1000000000 33979032\n') == '563046250\n'
    assert solve('1000000000 153662193\n') == '749048454\n'
    assert solve('999950884 4763832\n') == '121031764\n'
    assert solve('999950884 439471894\n') == '463969172\n'
    assert solve('999950884 562114809\n') == '881550795\n'
    assert solve('999950884 829327194\n') == '369714198\n'
    assert solve('735134400 809627511\n') == '64879363\n'
    print('OK')

if __name__ == '__main__':
    main()
