import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n0 1 1 0\n') == 'YES\n0->1->1->0\n'
    assert solve('2\n1 1\n') == 'NO\n'
    assert solve('1\n0\n') == 'YES\n0\n'
    assert solve('4\n0 0 0 0\n') == 'YES\n0->(0->0)->0\n'
    assert solve('6\n0 0 0 0 0 1\n') == 'NO\n'
    assert solve('20\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == 'NO\n'
    assert solve('20\n1 1 1 0 1 0 1 1 0 1 1 1 0 1 0 0 1 1 0 0\n') == 'YES\n1->1->1->0->1->0->1->1->0->1->1->1->0->1->0->(0->(1->1->0))->0\n'
    assert solve('1\n1\n') == 'NO\n'
    assert solve('2\n0 0\n') == 'NO\n'
    assert solve('2\n0 1\n') == 'NO\n'
    assert solve('2\n1 0\n') == 'YES\n1->0\n'
    assert solve('3\n0 0 0\n') == 'YES\n(0->0)->0\n'
    assert solve('3\n0 0 1\n') == 'NO\n'
    assert solve('3\n0 1 0\n') == 'YES\n0->1->0\n'
    assert solve('3\n0 1 1\n') == 'NO\n'
    assert solve('3\n1 0 0\n') == 'NO\n'
    assert solve('3\n1 0 1\n') == 'NO\n'
    assert solve('3\n1 1 0\n') == 'YES\n1->1->0\n'
    assert solve('3\n1 1 1\n') == 'NO\n'
    assert solve('4\n0 0 0 1\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
