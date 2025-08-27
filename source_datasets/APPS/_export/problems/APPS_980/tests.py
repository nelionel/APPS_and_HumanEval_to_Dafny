import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4\nabac\ncaab\nacba\n') == 'acab\n'
    assert solve('3 4\nkbbu\nkbub\nubkb\n') == 'kbub\n'
    assert solve('5 4\nabcd\ndcba\nacbd\ndbca\nzzzz\n') == '-1\n'
    assert solve('3 2\nxh\nxh\nxh\n') == 'hx\n'
    assert solve('3 4\nkbub\nkbbu\nubkb\n') == 'kbub\n'
    assert solve('1 2\nyu\n') == 'uy\n'
    assert solve('1 3\nvts\n') == 'tvs\n'
    assert solve('2 2\nnm\nnm\n') == 'mn\n'
    assert solve('2 3\nghn\nghn\n') == 'hgn\n'
    assert solve('3 2\ncg\ncg\ncg\n') == 'gc\n'
    assert solve('3 3\nuvh\nvhu\nhuv\n') == 'vuh\n'
    assert solve('100 2\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\nqz\n') == 'zq\n'
    assert solve('100 3\nzsk\nzsk\nzsk\nzsk\nskz\nskz\nkzs\nskz\nkzs\nkzs\nzsk\nkzs\nkzs\nkzs\nskz\nkzs\nskz\nskz\nkzs\nzsk\nkzs\nkzs\nkzs\nskz\nskz\nskz\nzsk\nskz\nzsk\nskz\nkzs\nskz\nskz\nskz\nkzs\nzsk\nzsk\nkzs\nskz\nskz\nkzs\nkzs\nskz\nkzs\nkzs\nskz\nkzs\nskz\nkzs\nkzs\nskz\nkzs\nkzs\nkzs\nkzs\nskz\nkzs\nskz\nskz\nskz\nskz\nzsk\nkzs\nskz\nzsk\nkzs\nskz\nskz\nskz\nkzs\nkzs\nskz\nskz\nkzs\nkzs\nskz\nzsk\nskz\nzsk\nkzs\nkzs\nskz\nkzs\nkzs\nkzs\nzsk\nkzs\nkzs\nzsk\nkzs\nskz\nzsk\nskz\nskz\nskz\nkzs\nzsk\nkzs\nkzs\nskz\n') == 'szk\n'
    assert solve('2 6\nabcdef\nbadcef\n') == 'bacdef\n'
    assert solve('5 5\neellh\nehlle\nehlle\nhelle\nhlele\n') == 'helle\n'
    assert solve('5 5\nzbibx\nzbbix\nzbibx\nxbibz\nxbibz\n') == 'zbibx\n'
    assert solve('5 5\ngyvnn\ngnvny\nvygnn\ngynvn\ngnvny\n') == 'gyvnn\n'
    assert solve('2 4\nabcd\nccdc\n') == '-1\n'
    assert solve('2 2\nab\ncd\n') == '-1\n'
    assert solve('2 4\nayax\nabac\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
