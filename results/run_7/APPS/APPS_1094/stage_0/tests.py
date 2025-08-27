import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\nalex\nivan\nroman\nivan\n') == 'ivan\nroman\nalex\n'
    assert solve('8\nalina\nmaria\nekaterina\ndarya\ndarya\nekaterina\nmaria\nalina\n') == 'alina\nmaria\nekaterina\ndarya\n'
    assert solve('1\nwdi\n') == 'wdi\n'
    assert solve('2\nypg\nypg\n') == 'ypg\n'
    assert solve('3\nexhll\nexhll\narruapexj\n') == 'arruapexj\nexhll\n'
    assert solve('3\nfv\nle\nle\n') == 'le\nfv\n'
    assert solve('8\nm\nm\nm\nm\nm\nm\nm\nm\n') == 'm\n'
    assert solve('10\nr\nr\ni\nw\nk\nr\nb\nu\nu\nr\n') == 'r\nu\nb\nk\nw\ni\n'
    assert solve('7\ne\nfau\ncmk\nnzs\nby\nwx\ntjmok\n') == 'tjmok\nwx\nby\nnzs\ncmk\nfau\ne\n'
    assert solve('6\nklrj\nwe\nklrj\nwe\nwe\nwe\n') == 'we\nklrj\n'
    assert solve('8\nzncybqmh\naeebef\nzncybqmh\nn\naeebef\nzncybqmh\nzncybqmh\nzncybqmh\n') == 'zncybqmh\naeebef\nn\n'
    assert solve('30\nkqqcbs\nvap\nkymomn\nj\nkqqcbs\nfuzlzoum\nkymomn\ndbh\nfuzlzoum\nkymomn\nvap\nvlgzs\ndbh\nvlgzs\nbvy\ndbh\nkymomn\nkymomn\neoqql\nkymomn\nkymomn\nkqqcbs\nvlgzs\nkqqcbs\nkqqcbs\nfuzlzoum\nvlgzs\nrylgdoo\nvlgzs\nrylgdoo\n') == 'rylgdoo\nvlgzs\nfuzlzoum\nkqqcbs\nkymomn\neoqql\ndbh\nbvy\nvap\nj\n'
    assert solve('40\nji\nv\nv\nns\nji\nn\nji\nv\nfvy\nvje\nns\nvje\nv\nhas\nv\nusm\nhas\nfvy\nvje\nkdb\nn\nv\nji\nji\nn\nhas\nv\nji\nkdb\nr\nvje\nns\nv\nusm\nn\nvje\nhas\nns\nhas\nn\n') == 'n\nhas\nns\nvje\nusm\nv\nr\nkdb\nji\nfvy\n'
    assert solve('50\njcg\nvle\njopb\nepdb\nnkef\nfv\nxj\nufe\nfuy\noqta\ngbc\nyuz\nec\nyji\nkuux\ncwm\ntq\nnno\nhp\nzry\nxxpp\ntjvo\ngyz\nkwo\nvwqz\nyaqc\njnj\nwoav\nqcv\ndcu\ngc\nhovn\nop\nevy\ndc\ntrpu\nyb\nuzfa\npca\noq\nnhxy\nsiqu\nde\nhphy\nc\nwovu\nf\nbvv\ndsik\nlwyg\n') == 'lwyg\ndsik\nbvv\nf\nwovu\nc\nhphy\nde\nsiqu\nnhxy\noq\npca\nuzfa\nyb\ntrpu\ndc\nevy\nop\nhovn\ngc\ndcu\nqcv\nwoav\njnj\nyaqc\nvwqz\nkwo\ngyz\ntjvo\nxxpp\nzry\nhp\nnno\ntq\ncwm\nkuux\nyji\nec\nyuz\ngbc\noqta\nfuy\nufe\nxj\nfv\nnkef\nepdb\njopb\nvle\njcg\n'
    assert solve('100\nvhh\nvhh\nvhh\nfa\nfa\nvhh\nvhh\nvhh\nfa\nfa\nfa\nvhh\nfa\nvhh\nvhh\nvhh\nfa\nvhh\nvhh\nfa\nfa\nfa\nfa\nfa\nfa\nvhh\nfa\nfa\nvhh\nvhh\nvhh\nfa\nfa\nfa\nvhh\nfa\nvhh\nfa\nvhh\nvhh\nfa\nvhh\nfa\nvhh\nvhh\nvhh\nfa\nvhh\nfa\nfa\nvhh\nfa\nvhh\nvhh\nvhh\nvhh\nfa\nvhh\nvhh\nvhh\nvhh\nfa\nvhh\nvhh\nvhh\nvhh\nvhh\nfa\nvhh\nvhh\nfa\nfa\nfa\nvhh\nfa\nfa\nvhh\nfa\nvhh\nfa\nfa\nfa\nfa\nfa\nfa\nvhh\nvhh\nfa\nvhh\nfa\nfa\nvhh\nfa\nfa\nvhh\nfa\nvhh\nvhh\nfa\nvhh\n') == 'vhh\nfa\n'
    assert solve('2\naa\nbb\n') == 'bb\naa\n'
    assert solve('2\naa\na\n') == 'a\naa\n'
    assert solve('3\naa\naa\naa\n') == 'aa\n'
    assert solve('5\naa\na\naa\na\naa\n') == 'aa\na\n'
    assert solve('7\naaaa\naaaa\naaa\na\naa\naaaaaaa\naaa\n') == 'aaa\naaaaaaa\naa\na\naaaa\n'
    print('OK')

if __name__ == '__main__':
    main()
