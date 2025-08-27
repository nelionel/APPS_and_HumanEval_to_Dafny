import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3 1\naba\n') == '7\n'
    assert solve('4 1 1\nabcd\n') == '4\n'
    assert solve('4 10 1\naaaa\n') == '12\n'
    assert solve('30 4114 2743\neeaeaebdacdbabccbddcaddcddceea\n') == '67201\n'
    assert solve('56 5 67\nbhcdbeededbhcdbaededchgdfeecedfaegbccbedggcdfgdddeahcdee\n') == '280\n'
    assert solve('10 7 56\nabaabaaaba\n') == '70\n'
    assert solve('10 1474 2527\nbbbabbbaaa\n') == '11371\n'
    assert solve('7 3040 61\naacaaca\n') == '6263\n'
    assert solve('15 50 38\nbaabbabbbbbaaba\n') == '366\n'
    assert solve('18 40 58\ncbbcbcabbcbccbcccc\n') == '472\n'
    assert solve('24 3 1\nabaaacabaaccabaccaaaabcc\n') == '19\n'
    assert solve('37 10 30\ncdddccbdcdcdcdbcbdcbcdddccadcdcddaaab\n') == '310\n'
    assert solve('44 100 5\ndbcbfcdbdfddbbdedfaddabbabdfdbdffccedfdbaadf\n') == '710\n'
    assert solve('79 1 2\nfifchfihhhfbijhhifcefgfjifdfchfdfjegiddhfagdhfiffhfijghdifbhfafedhdfcififcfaccj\n') == '70\n'
    assert solve('100 5 4\nbbbccccbaabccccaccaaabbcacbccabbbcaccaaacbbcbccbacbbccccbbaabcbcbbbbaababccbcbbcbbbccccbabcbaaccabaa\n') == '151\n'
    assert solve('1 3102 3554\nb\n') == '3102\n'
    assert solve('3 3310 2775\nndn\n') == '9395\n'
    assert solve('7 3519 1996\ngzgngzg\n') == '14549\n'
    assert solve('63 2655 1955\nynyiynyeynyiynylynyiynyeynyiynygynyiynyeynyiynylynyiynyeynyiyny\n') == '25705\n'
    assert solve('255 3880 4590\nwgwzwgwuwgwzwgwxwgwzwgwuwgwzwgwewgwzwgwuwgwzwgwxwgwzwgwuwgwzwgwkwgwzwgwuwgwzwgwxwgwzwgwuwgwzwgwewgwzwgwuwgwzwgwxwgwzwgwuwgwzwgwawgwzwgwuwgwzwgwxwgwzwgwuwgwzwgwewgwzwgwuwgwzwgwxwgwzwgwuwgwzwgwkwgwzwgwuwgwzwgwxwgwzwgwuwgwzwgwewgwzwgwuwgwzwgwxwgwzwgwuwgwzwgw\n') == '62460\n'
    print('OK')

if __name__ == '__main__':
    main()
