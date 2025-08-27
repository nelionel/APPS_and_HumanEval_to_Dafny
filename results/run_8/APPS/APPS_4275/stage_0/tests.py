import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('sippuu\n') == 'Yes\n'
    assert solve('iphone\n') == 'No\n'
    assert solve('coffee\n') == 'Yes\n'
    assert solve('dceett\n') == 'Yes\n'
    assert solve('otjjmm\n') == 'Yes\n'
    assert solve('zkrrcc\n') == 'Yes\n'
    assert solve('mdihxy\n') == 'No\n'
    assert solve('xuquqw\n') == 'No\n'
    assert solve('ilvegx\n') == 'No\n'
    assert solve('tcdrzv\n') == 'No\n'
    assert solve('abccde\n') == 'No\n'
    assert solve('abcdee\n') == 'No\n'
    assert solve('abcccc\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
