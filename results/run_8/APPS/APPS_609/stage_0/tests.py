import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\nxooox\noxoxo\nsoxoo\noxoxo\nxooox\n') == 'NO\n'
    assert solve('3\nwsw\nsws\nwsw\n') == 'YES\n'
    assert solve('3\nxpx\npxp\nxpe\n') == 'NO\n'
    assert solve('5\nliiil\nilili\niilii\nilili\nliiil\n') == 'YES\n'
    assert solve('7\nbwccccb\nckcccbj\nccbcbcc\ncccbccc\nccbcbcc\ncbcccbc\nbccccdt\n') == 'NO\n'
    assert solve('13\nsooooooooooos\nosoooooooooso\noosooooooosoo\nooosooooosooo\noooosooosoooo\nooooososooooo\noooooosoooooo\nooooososooooo\noooosooosoooo\nooosooooosooo\noosooooooosoo\nosoooooooooso\nsooooooooooos\n') == 'YES\n'
    assert solve('3\naaa\naaa\naaa\n') == 'NO\n'
    assert solve('3\naca\noec\nzba\n') == 'NO\n'
    assert solve('15\nrxeeeeeeeeeeeer\nereeeeeeeeeeere\needeeeeeeeeeoee\neeereeeeeeeewee\neeeereeeeebeeee\nqeeeereeejedyee\neeeeeerereeeeee\neeeeeeereeeeeee\neeeeeerereeeeze\neeeeereeereeeee\neeeereeeeegeeee\neeereeeeeeereee\neereeeeeeqeeved\ncreeeeeeceeeere\nreeerneeeeeeeer\n') == 'NO\n'
    assert solve('5\nxxxxx\nxxxxx\nxxxxx\nxxxxx\nxxxxx\n') == 'NO\n'
    assert solve('5\nxxxxx\nxxxxx\nxoxxx\nxxxxx\nxxxxx\n') == 'NO\n'
    assert solve('5\noxxxo\nxoxox\nxxxxx\nxoxox\noxxxo\n') == 'NO\n'
    assert solve('5\noxxxo\nxoxox\nxxoox\nxoxox\noxxxo\n') == 'NO\n'
    assert solve('5\noxxxo\nxoxox\nxxaxx\nxoxox\noxxxo\n') == 'NO\n'
    assert solve('5\noxxxo\nxoxox\noxoxx\nxoxox\noxxxo\n') == 'NO\n'
    assert solve('3\nxxx\naxa\nxax\n') == 'NO\n'
    assert solve('3\nxax\naxx\nxax\n') == 'NO\n'
    assert solve('3\nxax\naxa\nxxx\n') == 'NO\n'
    assert solve('3\nxax\nxxa\nxax\n') == 'NO\n'
    assert solve('3\nxax\naaa\nxax\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
