import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('abacaba\n') == 'No\n'
    assert solve('iiq\n') == 'Yes\n'
    assert solve('abba\n') == 'No\n'
    assert solve('a\n') == 'No\n'
    assert solve('abbbbbabba\n') == 'No\n'
    assert solve('pogfjssywv\n') == 'Yes\n'
    assert solve('aa\n') == 'Yes\n'
    assert solve('caabbc\n') == 'Yes\n'
    assert solve('caabbcd\n') == 'Yes\n'
    assert solve('cxxbbc\n') == 'Yes\n'
    assert solve('baaaab\n') == 'Yes\n'
    assert solve('axxxxbbaaa\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
