import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\ngennady\ngalya\nboris\nbill\ntoshik\nbilbo\ntorin\ngendalf\nsmaug\ngaladriel\n') == '11\n4 1\n2 5\n1 3\n5 2\n3 4\n'
    assert solve('1\na\na\n') == '1\n1 1\n'
    assert solve('2\na\na\na\na\n') == '2\n1 1\n2 2\n'
    assert solve('2\na\nb\na\na\n') == '1\n1 1\n2 2\n'
    assert solve('2\nb\nb\na\na\n') == '0\n1 1\n2 2\n'
    assert solve('2\na\nb\na\nb\n') == '2\n1 1\n2 2\n'
    assert solve('10\nbaa\na\nba\naabab\naa\nbaab\nbb\nabbbb\na\na\na\nba\nba\nbaabbb\nba\na\naabb\nbaa\nab\nb\n') == '17\n4 7\n8 9\n2 1\n9 6\n6 4\n1 8\n3 2\n7 10\n10 3\n5 5\n'
    assert solve('10\nabaabbaaa\nacccccaacabc\nacbaabaaabbca\naaccca\ncbbba\naaba\nacab\nac\ncbac\nca\nbbbbc\nbacbcbcaac\nc\ncba\na\nabba\nbcabc\nabcccaa\nab\na\n') == '10\n1 9\n6 5\n4 10\n8 6\n7 8\n9 4\n10 3\n3 2\n2 1\n5 7\n'
    assert solve('1\nzzzz\nyyx\n') == '0\n1 1\n'
    assert solve('1\naa\naaa\n') == '2\n1 1\n'
    assert solve('1\naaa\naa\n') == '2\n1 1\n'
    assert solve('10\nb\nb\na\na\na\na\nb\nb\na\nb\nb\na\na\na\nb\nb\nb\na\nb\nb\n') == '9\n3 2\n4 3\n5 4\n6 8\n1 1\n2 5\n7 6\n8 7\n10 9\n9 10\n'
    assert solve('10\na\nb\na\na\nc\na\na\na\na\na\nb\nc\nc\na\nc\nb\na\na\na\nc\n') == '6\n1 4\n3 7\n4 8\n6 9\n2 1\n5 2\n7 6\n8 3\n9 5\n10 10\n'
    assert solve('10\nw\nr\na\nc\nx\ne\nb\nx\nw\nx\nz\ng\nd\ny\ns\ny\nj\nh\nl\nu\n') == '0\n3 3\n7 2\n4 8\n6 7\n2 9\n1 5\n9 10\n5 4\n8 6\n10 1\n'
    print('OK')

if __name__ == '__main__':
    main()
