import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n5\nsouse\nhouhe\n3\ncat\ndog\n2\naa\naz\n3\nabc\nbca\n') == 'Yes\nNo\nNo\nNo\n'
    assert solve('10\n11\nartiovnldnp\nartiovsldsp\n2\naa\nzz\n2\naa\nxy\n2\nab\nba\n2\nza\nzz\n3\nabc\nbca\n16\naajjhdsjfdsfkadf\naajjhjsjfdsfkajf\n2\nix\nii\n2\noo\nqo\n2\npp\npa\n') == 'Yes\nYes\nNo\nNo\nNo\nNo\nYes\nNo\nNo\nNo\n'
    assert solve('1\n2\nab\ncd\n') == 'No\n'
    assert solve('1\n4\naacd\nbbdc\n') == 'No\n'
    assert solve('1\n4\naabb\ncccc\n') == 'No\n'
    assert solve('1\n2\nab\ncc\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
