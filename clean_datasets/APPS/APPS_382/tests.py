import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 3 4\ncodeforces\nfor\n1 3\n3 10\n5 6\n5 7\n') == '0\n1\n0\n1\n'
    assert solve('15 2 3\nabacabadabacaba\nba\n1 15\n3 4\n2 14\n') == '4\n0\n3\n'
    assert solve('3 5 2\naaa\nbaaab\n1 3\n1 1\n') == '0\n0\n'
    assert solve('11 3 66\nssszzzzsssz\nsss\n1 1\n1 2\n2 2\n1 3\n2 3\n3 3\n1 4\n2 4\n3 4\n4 4\n1 5\n2 5\n3 5\n4 5\n5 5\n1 6\n2 6\n3 6\n4 6\n5 6\n6 6\n1 7\n2 7\n3 7\n4 7\n5 7\n6 7\n7 7\n1 8\n2 8\n3 8\n4 8\n5 8\n6 8\n7 8\n8 8\n1 9\n2 9\n3 9\n4 9\n5 9\n6 9\n7 9\n8 9\n9 9\n1 10\n2 10\n3 10\n4 10\n5 10\n6 10\n7 10\n8 10\n9 10\n10 10\n1 11\n2 11\n3 11\n4 11\n5 11\n6 11\n7 11\n8 11\n9 11\n10 11\n11 11\n') == '0\n0\n0\n1\n0\n0\n1\n0\n0\n0\n1\n0\n0\n0\n0\n1\n0\n0\n0\n0\n0\n1\n0\n0\n0\n0\n0\n0\n1\n0\n0\n0\n0\n0\n0\n0\n1\n0\n0\n0\n0\n0\n0\n0\n0\n2\n1\n1\n1\n1\n1\n1\n1\n0\n0\n2\n1\n1\n1\n1\n1\n1\n1\n0\n0\n0\n'
    assert solve('5 5 15\nabaca\nabaca\n1 1\n1 2\n2 2\n1 3\n2 3\n3 3\n1 4\n2 4\n3 4\n4 4\n1 5\n2 5\n3 5\n4 5\n5 5\n') == '0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n1\n0\n0\n0\n0\n'
    assert solve('3 1 1\naaa\na\n1 2\n') == '2\n'
    assert solve('22 22 1\nbabbabbaabaaababbbbbbb\nabbbbbabbabbbabababbab\n1 22\n') == '0\n'
    assert solve('1 1 1\na\na\n1 1\n') == '1\n'
    assert solve('10 1 1\nccooddccdc\nc\n1 10\n') == '5\n'
    assert solve('5 3 5\naaaaa\naaa\n1 2\n1 5\n1 4\n1 3\n2 5\n') == '0\n3\n2\n1\n2\n'
    assert solve('10 10 1\nhackedhash\nfaaajetbmj\n1 10\n') == '0\n'
    assert solve('51 4 40\nlevuquangioiioiioiioiioiioiioiioiioiioiioiioiioiioi\nioii\n1 50\n2 50\n3 49\n4 48\n5 47\n6 46\n7 45\n8 44\n9 43\n10 42\n11 41\n10 40\n9 39\n8 38\n7 37\n6 36\n5 35\n4 34\n3 33\n2 32\n1 31\n2 30\n3 29\n4 28\n5 27\n6 26\n5 25\n4 24\n3 23\n2 22\n1 21\n2 20\n3 19\n4 18\n5 17\n6 16\n7 15\n8 14\n9 13\n10 12\n') == '13\n13\n13\n12\n12\n12\n11\n11\n11\n10\n9\n10\n9\n9\n9\n8\n8\n8\n7\n7\n7\n6\n6\n6\n5\n5\n5\n4\n4\n4\n3\n3\n3\n2\n2\n2\n1\n1\n1\n0\n'
    assert solve('43 3 30\ntriocchotriocchotriocchoochochooccococcococ\noco\n3 5\n33 35\n1 42\n12 32\n40 42\n1 34\n32 39\n9 39\n9 29\n11 22\n34 42\n33 33\n21 32\n5 41\n21 38\n1 2\n1 3\n1 4\n1 5\n1 6\n1 7\n1 8\n1 9\n1 10\n2 11\n2 12\n2 24\n2 42\n35 43\n11 33\n') == '0\n0\n2\n0\n1\n0\n1\n1\n0\n0\n2\n0\n0\n1\n1\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n2\n2\n0\n'
    assert solve('50 50 1\nqwsciaejnbtjybwvesgxoqjxjafmgxvpfjcnsoatqgtuhcfbnd\nwgjfewxqkbocfupcdnggixvvbcaweaobsoxopzohggiponjjsh\n1 50\n') == '0\n'
    assert solve('10 10 1\naaaaaaaaaa\naaadlynrgh\n1 10\n') == '0\n'
    assert solve('22 1 5\nlevuquangbestadvietnam\nn\n1 22\n3 5\n2 5\n21 22\n2 22\n') == '2\n0\n0\n0\n2\n'
    assert solve('25 2 5\ntruongminhtriyeutranmaile\ntr\n1 25\n2 24\n1 12\n12 25\n1 2\n') == '3\n2\n2\n1\n1\n'
    assert solve('3 1 6\nbaa\na\n1 1\n1 2\n1 3\n2 2\n2 3\n3 3\n') == '0\n1\n2\n1\n2\n1\n'
    assert solve('19 19 1\nsqfhspmmatslxtdayek\ntkfwlqxzkumlijleskx\n1 19\n') == '0\n'
    assert solve('11 11 1\nrmeejqgfsxn\nijlctpntrix\n1 11\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
