import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n1 2\nba\nac\n') == '1\n'
    assert solve('3\n1 3 1\naa\nba\nac\n') == '1\n'
    assert solve('2\n5 5\nbbb\naaa\n') == '-1\n'
    assert solve('2\n3 3\naaa\naa\n') == '-1\n'
    assert solve('4\n0 0 8 6\nbi\nqp\nbt\nya\n') == '8\n'
    assert solve('5\n8 0 4 8 2\nac\ncl\ngg\ngm\nfs\n') == '2\n'
    assert solve('10\n7 7 0 0 0 1 6 6 7 3\ndv\ngb\nvg\nxg\nkt\nml\nqm\nnq\nrt\nxn\n') == '6\n'
    assert solve('3\n999999999 999999999 999999999\nxosbqqnmxq\nsdbvjhvytx\naydpuidgvy\n') == '1999999998\n'
    assert solve('3\n228 1488 228\nkek\nlol\nmda\n') == '0\n'
    assert solve('2\n1 1\naa\naa\n') == '0\n'
    assert solve('2\n1000000000 1000000000\nba\nac\n') == '1000000000\n'
    assert solve('5\n1000000000 1000000000 1000000000 1000000000 1000000000\nea\ndb\ncc\nbd\nae\n') == '4000000000\n'
    assert solve('3\n1000000000 1000000000 1000000000\nca\nda\nab\n') == '3000000000\n'
    assert solve('2\n1000000000 1000000000\naba\naab\n') == '1000000000\n'
    assert solve('3\n1000000000 1000000000 1000000000\nza\nyb\nxc\n') == '2000000000\n'
    assert solve('11\n1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000\naz\nzb\nzc\nzd\nez\nfz\ngz\nzh\niz\nzj\nkz\n') == '5000000000\n'
    assert solve('10\n1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000\nzaaaaaaaaaa\nyaaaaaaaaa\nxaaaaaaaa\nwaaaaaaa\nvaaaaaa\nuaaaaa\ntaaaa\nsaaa\nraa\nqa\n') == '9000000000\n'
    assert solve('6\n1000000000 1000000000 1000000000 1000000000 1000000000 1000000000\nza\nyb\nxc\nwd\nve\nuf\n') == '5000000000\n'
    assert solve('5\n0 1000000000 1000000000 1000000000 1000000000\nb\nab\nab\nab\nab\n') == '4000000000\n'
    assert solve('4\n1000000000 1000000000 1000000000 1000000000\nzaaaaaaaaaaaaaaa\nybbbbbbbbbbbbbbb\nxccccccccccccccc\nwddddddddddddddd\n') == '3000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
