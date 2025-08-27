import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\naa\nabacaba\nxdd\n') == '-1\naaaabbc\nddx\n'
    assert solve('100\naa\nb\ncbc\nc\nbab\nc\nbdb\ndd\nhfh\nebe\nb\nf\ngg\na\nm\nkkk\nqq\ni\noo\nss\ntt\nere\njgj\nqiq\nkk\nn\naaa\nb\naa\nb\nc\na\nf\ne\na\naa\nff\ne\na\nafa\no\nmom\nqq\nf\niii\nh\njj\njj\nkgk\nbb\nhih\nj\na\naaa\nbb\nbab\ne\naa\nd\nb\nfdf\nibi\nbb\nfhf\ncc\nf\ngig\nene\nbob\na\nrcr\ndd\nb\nvv\nl\nbb\nrr\njj\naa\nbab\naba\naa\ncbc\naa\ncec\nff\nici\naa\ndd\nglg\naha\nll\ngg\np\nll\nhh\nsls\nnon\nmm\noho\n') == '-1\n-1\nbcc\n-1\nabb\n-1\nbbd\n-1\nfhh\nbee\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\neer\ngjj\niqq\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\naaf\n-1\nmmo\n-1\n-1\n-1\n-1\n-1\n-1\ngkk\n-1\nhhi\n-1\n-1\n-1\n-1\nabb\n-1\n-1\n-1\n-1\ndff\nbii\n-1\nffh\n-1\n-1\nggi\neen\nbbo\n-1\ncrr\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\nabb\naab\n-1\nbcc\n-1\ncce\n-1\ncii\n-1\n-1\nggl\naah\n-1\n-1\n-1\n-1\n-1\nlss\nnno\n-1\nhoo\n'
    assert solve('1\naabb\n') == 'aabb\n'
    assert solve('1\nab\n') == 'ab\n'
    assert solve('3\nab\na\nab\n') == 'ab\n-1\nab\n'
    assert solve('1\nak\n') == 'ak\n'
    assert solve('1\ncbacba\n') == 'aabbcc\n'
    assert solve('1\nabb\n') == 'abb\n'
    assert solve('1\nddx\n') == 'ddx\n'
    assert solve('1\nxy\n') == 'xy\n'
    assert solve('1\naab\n') == 'aab\n'
    assert solve('1\nabc\n') == 'abc\n'
    assert solve('1\naad\n') == 'aad\n'
    assert solve('1\naaxx\n') == 'aaxx\n'
    assert solve('1\naabbcc\n') == 'aabbcc\n'
    assert solve('1\nyyz\n') == 'yyz\n'
    assert solve('1\naaabb\n') == 'aaabb\n'
    assert solve('1\nabbabab\n') == 'aaabbbb\n'
    assert solve('1\naaab\n') == 'aaab\n'
    assert solve('1\naax\n') == 'aax\n'
    print('OK')

if __name__ == '__main__':
    main()
