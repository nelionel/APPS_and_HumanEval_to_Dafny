import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8\nfced\nxyz\nr\ndabcef\naz\naa\nbad\nbabc\n') == 'Yes\nYes\nYes\nYes\nNo\nNo\nNo\nNo\n'
    assert solve('44\nops\ntest\nyes\nno\nac\nbc\ncb\nz\na\nq\nr\nu\nqq\nop\npo\nxu\nux\nxy\nyx\na\nab\nabc\nabcd\nabcde\nabcdef\nabcdefg\nbcdefg\ncdefg\ndefg\nefgd\nefef\nabacaba\nabz\naoi\nioi\ncodeforces\nklmn\nnmlk\nkln\nklmnl\nkmn\nkklmn\nklmnn\naklkmn\n') == 'No\nNo\nNo\nYes\nNo\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nNo\nYes\nYes\nNo\nNo\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nNo\nNo\nNo\nNo\nNo\nNo\nYes\nYes\nNo\nNo\nNo\nNo\nNo\nNo\n'
    assert solve('1\nf\n') == 'Yes\n'
    assert solve('1\nshohrukh\n') == 'No\n'
    assert solve('69\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\nabc\n') == 'Yes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\n'
    assert solve('1\nshohruk\n') == 'No\n'
    assert solve('1\nshohru\n') == 'No\n'
    assert solve('1\nshohr\n') == 'No\n'
    assert solve('1\nshoh\n') == 'No\n'
    assert solve('1\nsho\n') == 'No\n'
    assert solve('1\nshh\n') == 'No\n'
    assert solve('1\nshhh\n') == 'No\n'
    assert solve('1\nshhhh\n') == 'No\n'
    assert solve('1\nsoo\n') == 'No\n'
    assert solve('1\naadde\n') == 'No\n'
    assert solve('1\nsooo\n') == 'No\n'
    assert solve('1\nsdfalusdbfja\n') == 'No\n'
    assert solve('1\nabcxyz\n') == 'No\n'
    assert solve('1\naaaab\n') == 'No\n'
    assert solve('1\nbcef\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
