import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\nabb\ncacc\naaa\nbbb\n') == '9'
    assert solve('5\na\na\nbcbcb\ncdecdecdecdecdecde\naaaa\n') == '6'
    assert solve('1\na\n') == '1'
    assert solve('2\nz\nz\n') == '2'
    assert solve('5\nabcde\nfghij\nklmno\npqrst\nuvwxy\n') == '0'
    assert solve('6\ngggggg\ngggggg\ngggggg\ngggggg\ngggggg\ngggggg\n') == '36'
    assert solve('6\naaaaaa\naaaaaa\nbbbbbb\nbbbbbb\naaabbb\nababab\n') == '36'
    assert solve('1\nabc\n') == '0'
    assert solve('2\nabc\nbca\n') == '0'
    assert solve('3\nab\nba\nzzz\n') == '4'
    assert solve('3\nab\nba\nzzzzz\n') == '5'
    assert solve('5\nzzz\nzzzz\nzz\nz\naaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == '37'
    assert solve('26\nq\nw\ne\nr\nt\ny\nu\ni\no\np\na\ns\nd\nf\ng\nh\nj\nk\nl\nz\nx\nc\nv\nb\nn\nm\n') == '2'
    assert solve('5\nzzz\nzzzz\nzz\nz\naaaaaaaaaaaaaaaaaaaaaaaaaaaf\n') == '28'
    assert solve('7\npavel\nerika\nalexxxxxxx\ngracio\nzhenya\nsudarev\nchelyaba\n') == '0'
    assert solve('31\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\nfml\n') == '0'
    assert solve('5\nzloyfreid\ngraciocode\nschooldiary\nkazakov\nevgesha\n') == '0'
    assert solve('4\nurkop\nvisualac\ngnutl\nwtf\n') == '0'
    assert solve('3\naa\nb\nccc\n') == '5'
    assert solve('3\na\nbd\ncaaaaaaa\n') == '9'
    print('OK')

if __name__ == '__main__':
    main()
