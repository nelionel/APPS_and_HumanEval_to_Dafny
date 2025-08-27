import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8\n4 4\n1 3\n3 1\n') == 'YES\n'
    assert solve('8\n4 4\n2 3\n1 6\n') == 'NO\n'
    assert solve('8\n3 5\n1 2\n6 1\n') == 'NO\n'
    assert solve('1000\n500 200\n350 300\n400 401\n') == 'YES\n'
    assert solve('1000\n600 600\n700 653\n650 701\n') == 'YES\n'
    assert solve('999\n999 999\n998 1\n1 998\n') == 'YES\n'
    assert solve('3\n1 1\n3 2\n2 3\n') == 'YES\n'
    assert solve('50\n2 3\n1 1\n50 50\n') == 'NO\n'
    assert solve('75\n16 12\n75 75\n1 1\n') == 'NO\n'
    assert solve('75\n16 12\n75 1\n1 75\n') == 'NO\n'
    assert solve('4\n1 2\n4 1\n4 4\n') == 'NO\n'
    assert solve('4\n1 2\n4 3\n4 4\n') == 'YES\n'
    assert solve('4\n1 2\n3 1\n4 1\n') == 'YES\n'
    assert solve('4\n2 3\n3 1\n4 2\n') == 'YES\n'
    assert solve('20\n5 10\n7 7\n8 8\n') == 'YES\n'
    assert solve('20\n9 10\n12 16\n13 17\n') == 'YES\n'
    assert solve('20\n11 10\n18 12\n12 18\n') == 'YES\n'
    assert solve('20\n11 10\n12 18\n18 11\n') == 'YES\n'
    assert solve('1000\n500 500\n2 3\n700 3\n') == 'NO\n'
    assert solve('1000\n500 500\n893 450\n891 449\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
