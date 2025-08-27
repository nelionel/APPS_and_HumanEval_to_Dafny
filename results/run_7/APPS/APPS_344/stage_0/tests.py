import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('sumimasen\n') == 'YES\n'
    assert solve('ninja\n') == 'YES\n'
    assert solve('codeforces\n') == 'NO\n'
    assert solve('auuaoonntanonnuewannnnpuuinniwoonennyolonnnvienonpoujinndinunnenannmuveoiuuhikucuziuhunnnmunzancenen\n') == 'YES\n'
    assert solve('n\n') == 'YES\n'
    assert solve('necnei\n') == 'NO\n'
    assert solve('nternn\n') == 'NO\n'
    assert solve('aucunuohja\n') == 'NO\n'
    assert solve('a\n') == 'YES\n'
    assert solve('b\n') == 'NO\n'
    assert solve('nn\n') == 'YES\n'
    assert solve('nnnzaaa\n') == 'YES\n'
    assert solve('zn\n') == 'NO\n'
    assert solve('ab\n') == 'NO\n'
    assert solve('aaaaaaaaaa\n') == 'YES\n'
    assert solve('aaaaaaaaab\n') == 'NO\n'
    assert solve('aaaaaaaaan\n') == 'YES\n'
    assert solve('baaaaaaaaa\n') == 'YES\n'
    assert solve('naaaaaaaaa\n') == 'YES\n'
    assert solve('nbaaaaaaaa\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
