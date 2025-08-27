import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\nhello\nhello\nhello\nhelloo\nhello\nhlllloo\nhello\nhelo\n') == 'YES\nYES\nNO\nNO\n'
    assert solve('5\naa\nbb\ncodeforces\ncodeforce\npolycarp\npoolycarpp\naaaa\naaaab\nabcdefghijklmnopqrstuvwxyz\nzabcdefghijklmnopqrstuvwxyz\n') == 'NO\nNO\nYES\nNO\nNO\n'
    assert solve('10\naaaa\naaaab\naaaa\nbaaaa\na\naaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\na\nb\naaaaa\naaaa\nabcdefghijklmnopqrstuvwxyz\nzabcdefghijklmnopqrstuvwxyz\naaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\naaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaba\naaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\nabaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\nzz\nz\naaaabbbbaaaa\naaaaabbbaaaa\n') == 'NO\nNO\nYES\nNO\nNO\nNO\nNO\nNO\nNO\nNO\n'
    assert solve('10\nab\naaaaaaaaaaaaaaaaaaaab\nab\nabbbbbbbbbbbbbbbbbbbb\nabb\nabbbbbbbbbbbbbbbbbbbb\nabbbba\nabbbba\nqwertyuiopasdfghjklzxcvbnm\nqqwweerrttyyuuiiooppaassddffgghhjjkkllzzxxccvvbbnnmm\nababababababababababababab\naabbababababababababababab\nababababababababababababab\nabaabbabababababababababaabbab\na\naa\na\na\nabacabadabacaba\nabbacccabbaddddabbacccabba\n') == 'YES\nYES\nYES\nYES\nYES\nNO\nYES\nYES\nYES\nYES\n'
    print('OK')

if __name__ == '__main__':
    main()
