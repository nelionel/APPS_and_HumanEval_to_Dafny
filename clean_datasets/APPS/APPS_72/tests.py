import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\nKuroo\nShiro\nKatie\n') == 'Kuro\n'
    assert solve('7\ntreasurehunt\nthreefriends\nhiCodeforces\n') == 'Shiro\n'
    assert solve('1\nabcabc\ncbabac\nababca\n') == 'Katie\n'
    assert solve('15\nfoPaErcvJ\nmZaxowpbt\nmkuOlaHRE\n') == 'Draw\n'
    assert solve('1\naaaaaaaaaa\nAAAAAAcAAA\nbbbbbbzzbb\n') == 'Shiro\n'
    assert solve('60\nddcZYXYbZbcXYcZdYbddaddYaZYZdaZdZZdXaaYdaZZZaXZXXaaZbb\ndcdXcYbcaXYaXYcacYabYcbZYdacaYbYdXaccYXZZZdYbbYdcZZZbY\nXaZXbbdcXaadcYdYYcbZdcaXaYZabbXZZYbYbcXbaXabcXbXadbZYZ\n') == 'Draw\n'
    assert solve('9174\nbzbbbzzzbbzzccczzccczzbzbzcbzbbzccbzcccbccczzbbcbbzbzzzcbczbzbzzbbbczbbcbzzzbcbzczbcczb\ndbzzzccdcdczzzzzcdczbbzcdzbcdbzzdczbzddcddbdbzzzczcczzbdcbbzccbzzzdzbzddcbzbdzdcczccbdb\nzdczddzcdddddczdczdczdcdzczddzczdzddczdcdcdzczczzdzccdccczczdzczczdzcdddzddzccddcczczzd\n') == 'Draw\n'
    assert solve('727\nbaabbabbbababbbbaaaabaabbaabababaaababaaababbbbababbbbbbbbbbaaabaabbbbbbbbaaaabaabbaaabaabbabaa\nddcdcccccccdccdcdccdddcddcddcddddcdddcdcdccddcdddddccddcccdcdddcdcccdccccccdcdcdccccccdccccccdc\nfffeefeffeefeeeeffefffeeefffeefffefeefefeeeffefefefefefefffffffeeeeeffffeefeeeeffffeeeeeefeffef\n') == 'Draw\n'
    assert solve('61\nbzqiqprzfwddqwctcrhnkqcsnbmcmfmrgaljwieajfouvuiunmfbrehxchupmsdpwilwu\njyxxujvxkwilikqeegzxlyiugflxqqbwbujzedqnlzucdnuipacatdhcozuvgktwvirhs\ntqiahohijwfcetyyjlkfhfvkhdgllxmhyyhhtlhltcdspusyhwpwqzyagtsbaswaobwub\n') == 'Katie\n'
    assert solve('30\njAjcdwkvcTYSYBBLniJIIIiubKWnqeDtUiaXSIPfhDTOrCWBQetm\nPQPOTgqfBWzQvPNeEaUaPQGdUgldmOZsBtsIqZGGyXozntMpOsyY\nNPfvGxMqIULNWOmUrHJfsqORUHkzKQfecXsTzgFCmUtFmIBudCJr\n') == 'Draw\n'
    assert solve('3\nabcabcabcabcdddabc\nzxytzytxxtytxyzxyt\nfgffghfghffgghghhh\n') == 'Katie\n'
    assert solve('3\naaaaa\naaaaa\naaaab\n') == 'Draw\n'
    assert solve('3\naaaaaaa\naaaabcd\nabcdefg\n') == 'Draw\n'
    assert solve('3\naaaaaaa\naaabcde\nabcdefg\n') == 'Kuro\n'
    assert solve('3\naaaaaaa\naaaabbb\nabcdefg\n') == 'Draw\n'
    assert solve('3\naaa\nbbb\nabc\n') == 'Draw\n'
    assert solve('3\naaaaa\nabcde\nabcde\n') == 'Kuro\n'
    assert solve('3\naaaaa\nqwert\nlkjhg\n') == 'Kuro\n'
    assert solve('3\naaaaa\nbbbbb\naabcd\n') == 'Draw\n'
    assert solve('3\nabcde\nfghij\nkkkkk\n') == 'Katie\n'
    print('OK')

if __name__ == '__main__':
    main()
