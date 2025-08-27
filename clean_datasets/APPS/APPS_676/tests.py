import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n1\n1\n') == 'YES\n3\n3\n'
    assert solve('3\n1\n1\n1\n') == 'NO\n'
    assert solve('4\n1\n2\n2\n3\n') == 'YES\n'
    assert solve('0\n') == 'YES\n1\n1\n3\n3\n'
    assert solve('1\n125\n') == 'YES\n125\n375\n375\n'
    assert solve('2\n472\n107\n') == 'NO\n'
    assert solve('3\n215\n137\n256\n') == 'NO\n'
    assert solve('4\n49\n464\n28\n118\n') == 'NO\n'
    assert solve('4\n172\n84\n252\n163\n') == 'NO\n'
    assert solve('2\n66\n135\n') == 'YES\n198\n129\n'
    assert solve('1\n190\n') == 'YES\n190\n570\n570\n'
    assert solve('3\n184\n100\n71\n') == 'YES\n213\n'
    assert solve('3\n361\n387\n130\n') == 'NO\n'
    assert solve('3\n146\n247\n182\n') == 'NO\n'
    assert solve('3\n132\n44\n126\n') == 'YES\n50\n'
    assert solve('2\n172\n148\n') == 'YES\n444\n420\n'
    assert solve('3\n276\n311\n442\n') == 'NO\n'
    assert solve('3\n324\n301\n131\n') == 'YES\n108\n'
    assert solve('4\n186\n129\n119\n62\n') == 'YES\n'
    assert solve('3\n31\n72\n65\n') == 'YES\n24\n'
    print('OK')

if __name__ == '__main__':
    main()
