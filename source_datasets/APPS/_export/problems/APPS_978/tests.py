import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n.135\n1247\n3468\n5789\n') == 'YES\n'
    assert solve('5\n..1.\n1111\n..1.\n..1.\n') == 'YES\n'
    assert solve('1\n....\n12.1\n.2..\n.2..\n') == 'NO\n'
    assert solve('1\n....\n....\n....\n....\n') == 'YES\n'
    assert solve('1\n6981\n.527\n4163\n2345\n') == 'YES\n'
    assert solve('5\n9999\n9999\n9999\n9999\n') == 'NO\n'
    assert solve('2\n4444\n3333\n2222\n1111\n') == 'YES\n'
    assert solve('3\n2123\n1232\n2321\n3213\n') == 'NO\n'
    assert solve('2\n1...\n.1..\n..1.\n...1\n') == 'YES\n'
    assert solve('2\n1.1.\n.1.1\n2.2.\n.222\n') == 'NO\n'
    assert solve('1\n1..2\n.3.4\n567.\n.89.\n') == 'YES\n'
    assert solve('1\n1122\n3344\n5588\n6699\n') == 'YES\n'
    assert solve('4\n1111\n1221\n1221\n1111\n') == 'NO\n'
    assert solve('5\n3141\n5926\n5358\n9793\n') == 'YES\n'
    assert solve('5\n5454\n4343\n3232\n2121\n') == 'YES\n'
    assert solve('5\n1222\n2221\n2221\n1122\n') == 'NO\n'
    assert solve('4\n...1\n..2.\n.3..\n4...\n') == 'YES\n'
    assert solve('1\n....\n5..5\n6..6\n7..7\n') == 'YES\n'
    assert solve('1\n9875\n8643\n7421\n531.\n') == 'YES\n'
    assert solve('1\n..1.\n..1.\n..1.\n..1.\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
