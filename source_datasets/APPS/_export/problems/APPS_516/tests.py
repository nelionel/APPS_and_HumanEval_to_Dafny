import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5\nabc\nxaybz\n') == '2\n2 3 \n'
    assert solve('4 10\nabcd\nebceabazcd\n') == '1\n2 \n'
    assert solve('1 1\na\na\n') == '0\n\n'
    assert solve('1 1\na\nz\n') == '1\n1 \n'
    assert solve('3 5\naaa\naaaaa\n') == '0\n\n'
    assert solve('3 5\naaa\naabaa\n') == '1\n3 \n'
    assert solve('5 5\ncoder\ncored\n') == '2\n3 5 \n'
    assert solve('1 1\nz\nz\n') == '0\n\n'
    assert solve('1 2\nf\nrt\n') == '1\n1 \n'
    assert solve('1 2\nf\nfg\n') == '0\n\n'
    assert solve('1 2\nf\ngf\n') == '0\n\n'
    assert solve('2 5\naa\naabaa\n') == '0\n\n'
    assert solve('2 5\naa\navaca\n') == '1\n2 \n'
    assert solve('3 5\naaa\nbbbbb\n') == '3\n1 2 3 \n'
    assert solve('3 5\naba\ncbcbc\n') == '2\n1 3 \n'
    assert solve('3 5\naba\nbbbbb\n') == '2\n1 3 \n'
    assert solve('3 5\naaa\naabvd\n') == '1\n3 \n'
    assert solve('3 5\nvvv\nbqavv\n') == '1\n1 \n'
    assert solve('10 100\nmpmmpmmmpm\nmppppppmppmmpmpppmpppmmpppmpppppmpppmmmppmpmpmmmpmmpmppmmpppppmpmppppmmppmpmppmmmmpmmppmmmpmpmmmpppp\n') == '2\n5 6 \n'
    assert solve('26 26\nabcdefghijklmnopqrstuvwxyz\nffffffffffffffffffffffffff\n') == '25\n1 2 3 4 5 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 \n'
    print('OK')

if __name__ == '__main__':
    main()
