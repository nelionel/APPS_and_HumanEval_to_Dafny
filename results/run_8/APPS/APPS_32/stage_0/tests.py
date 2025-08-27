import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n7500 South\n10000 East\n3500 North\n4444 West\n4000 North\n') == 'YES\n'
    assert solve('2\n15000 South\n4000 East\n') == 'NO\n'
    assert solve('5\n20000 South\n1000 North\n1000000 West\n9000 North\n10000 North\n') == 'YES\n'
    assert solve('3\n20000 South\n10 East\n20000 North\n') == 'NO\n'
    assert solve('2\n1000 North\n1000 South\n') == 'NO\n'
    assert solve('4\n50 South\n50 North\n15000 South\n15000 North\n') == 'YES\n'
    assert solve('1\n1 South\n') == 'NO\n'
    assert solve('1\n1 East\n') == 'NO\n'
    assert solve('2\n1000000 South\n1000000 North\n') == 'NO\n'
    assert solve('1\n149 South\n') == 'NO\n'
    assert solve('1\n16277 East\n') == 'NO\n'
    assert solve('1\n19701 South\n') == 'NO\n'
    assert solve('1\n3125 South\n') == 'NO\n'
    assert solve('1\n6549 South\n') == 'NO\n'
    assert solve('1\n2677 South\n') == 'NO\n'
    assert solve('1\n6101 South\n') == 'NO\n'
    assert solve('1\n9525 South\n') == 'NO\n'
    assert solve('1\n5653 South\n') == 'NO\n'
    assert solve('2\n15072 South\n15072 North\n') == 'YES\n'
    assert solve('2\n11200 South\n11200 North\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
