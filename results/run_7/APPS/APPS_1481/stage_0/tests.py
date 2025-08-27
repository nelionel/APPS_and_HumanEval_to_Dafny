import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\nxxo\nxox\noxx\n') == 'YES\n'
    assert solve('4\nxxxo\nxoxo\noxox\nxxxx\n') == 'NO\n'
    assert solve('1\no\n') == 'YES\n'
    assert solve('2\nox\nxo\n') == 'YES\n'
    assert solve('2\nxx\nxo\n') == 'NO\n'
    assert solve('3\nooo\noxo\nxoo\n') == 'NO\n'
    assert solve('3\nxxx\nxxo\nxxo\n') == 'NO\n'
    assert solve('4\nxooo\nooxo\noxoo\nooox\n') == 'YES\n'
    assert solve('4\noooo\noxxo\nxoxo\noooo\n') == 'NO\n'
    assert solve('5\noxoxo\nxxxxx\noxoxo\nxxxxx\noxoxo\n') == 'YES\n'
    assert solve('5\nxxxox\nxxxxo\nxoxox\noxoxx\nxoxxx\n') == 'NO\n'
    assert solve('10\nxoxooooooo\noxxoxxxxxo\nxxooxoooxo\noooxxoxoxo\noxxxooooxo\noxooooxxxo\noxoxoxxooo\noxoooxooxx\noxxxxxoxxo\noooooooxox\n') == 'YES\n'
    assert solve('10\nxxxxxxxoox\nxooxxooooo\noxoooxxooo\nxoxxxxxxxx\nxxoxooxxox\nooxoxxooox\nooxxxxxooo\nxxxxoxooox\nxoxxooxxxx\noooooxxoxo\n') == 'NO\n'
    assert solve('19\noxoxoxoxooxoooxxoox\nxxxxxxxxoxxoxoooooo\noxoxoxooxxxooxxxooo\nxxoxxxooxooxxxoxxox\noxoxooxxxooooxxoxox\nxxxoooxoxxoxxoxxxoo\noxooxxxoooooxxoooxo\nxxooxooxoxxoxxoxxoo\noxxxxooooxxxooooxxx\nooxooxoxxoxxoxooxoo\nxxxooooxxxooooxoxox\noooxoxooxxoxooxooxx\nxxoooxxxooooxxoooxo\nooxxxooxoxooxooxxxx\nxoxoxxooxoxxxooxoxo\nxoxxoxoxooxooxxxxxx\noooxxxooxxxooxoxoxo\nxoooooxoxooxxxxxxxo\nxooxxoooxxoxoxoxoxx\n') == 'NO\n'
    assert solve('12\nxxooxxoxxxoo\nxxoooxoxoxoo\nooxoxoxxooxx\nooxxooooxoxo\nxxxxxxxxoxxx\noxooooxxxooo\noxxoxoxoooxx\nxxxxxxxooxox\noxoooooxoxxx\nxxooxxoxxoxx\noxxxxxxxooxx\nooxoxooxxooo\n') == 'NO\n'
    assert solve('2\noo\nxx\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
