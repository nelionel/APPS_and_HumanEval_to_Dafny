import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('oder atc\n') == 'atcoder\n'
    assert solve('humu humu\n') == 'humuhumu\n'
    assert solve('c a\n') == 'ac\n'
    assert solve('oekdkfjdjgjknbfkwnfnhaoekdkfjdjgjknbfkwnfnhahjekkengkfoekdkfjdjgjknbfkwnfnhaoekdkfjdjgjknbfkwnfnhahj yowkymbmhkkgjjeokdlakbndkkworqotkfnblgpnkkrogjrfnvmbjisnbkzvmbnrrrigeoibgpefjobvmovpqosqoqrgrkengrlk\n') == 'yowkymbmhkkgjjeokdlakbndkkworqotkfnblgpnkkrogjrfnvmbjisnbkzvmbnrrrigeoibgpefjobvmovpqosqoqrgrkengrlkoekdkfjdjgjknbfkwnfnhaoekdkfjdjgjknbfkwnfnhahjekkengkfoekdkfjdjgjknbfkwnfnhaoekdkfjdjgjknbfkwnfnhahj\n'
    assert solve('dttd dttddttddttddttddttddttddttddttddttddttddttddttddttddttddttddttddttddttddttddttddttddttddttddttddttd\n') == 'dttddttddttddttddttddttddttddttddttddttddttddttddttddttddttddttddttddttddttddttddttddttddttddttddttddttd\n'
    assert solve('mmkmkmkmkkkmkkkmmmkkkmkmkmmkkkmmkkkkmmmkkkmmkmmkmkmkmmkmkkmkmkmmmmkkkmkkkmmmkkkkkkmkmmmkmmmk zk\n') == 'zkmmkmkmkmkkkmkkkmmmkkkmkmkmmkkkmmkkkkmmmkkkmmkmmkmkmkmmkmkkmkmkmmmmkkkmkkkmmmkkkkkkmkmmmkmmmk\n'
    print('OK')

if __name__ == '__main__':
    main()
