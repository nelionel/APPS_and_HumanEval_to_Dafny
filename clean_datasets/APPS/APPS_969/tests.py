import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('abc\ncbaabc\n') == '2\n3 1\n1 3\n'
    assert solve('aaabrytaaa\nayrat\n') == '3\n1 1\n6 5\n8 7\n'
    assert solve('ami\nno\n') == '-1\n'
    assert solve('r\nr\n') == '1\n1 1\n'
    assert solve('r\nb\n') == '-1\n'
    assert solve('randb\nbandr\n') == '3\n5 5\n2 4\n1 1\n'
    assert solve('aaaaaa\naaaaa\n') == '1\n1 5\n'
    assert solve('aaaaaa\naaaaaaa\n') == '2\n1 6\n1 1\n'
    assert solve('qwerty\nywertyrewqqq\n') == '5\n6 6\n2 6\n4 1\n1 1\n1 1\n'
    assert solve('qwerty\nytrewq\n') == '1\n6 1\n'
    assert solve('azaza\nzazaz\n') == '2\n2 5\n2 2\n'
    assert solve('mnbvcxzlkjhgfdsapoiuytrewq\nqwertyuiopasdfghjklzxcvbnm\n') == '1\n26 1\n'
    assert solve('imnothalfthemaniusedtobetheresashadowhangingovermeohyesterdaycamesuddenlywgk\nallmytroublesseemedsofarawaynowitlooksasthoughtheyreheretostayohibelieveinyesterday\n') == '52\n7 8\n8 8\n2 2\n53 53\n5 5\n28 28\n4 4\n17 17\n23 23\n8 8\n29 30\n18 19\n12 13\n19 20\n18 18\n4 4\n9 9\n7 7\n28 28\n7 7\n37 37\n60 61\n3 4\n37 37\n1 1\n5 5\n8 8\n4 4\n4 4\n76 76\n30 32\n5 6\n4 4\n17 17\n41 41\n26 25\n11 12\n53 53\n28 26\n27 29\n21 22\n55 56\n60 61\n51 52\n1 1\n23 24\n8 8\n1 1\n47 46\n12 12\n42 43\n53 61\n'
    assert solve('woohoowellilieandimeasyallthetimebutimneversurewhyineedyoupleasedtomeetyouf\nwoohoowhenifeelheavymetalwoohooandimpinsandimneedles\n') == '22\n1 7\n28 29\n52 51\n75 75\n53 54\n9 9\n28 29\n15 15\n41 41\n23 23\n19 20\n27 27\n24 25\n1 6\n15 19\n59 59\n51 52\n63 62\n16 19\n52 55\n60 61\n22 22\n'
    assert solve('woohoowhenifeelheavymetalwoohooandimpinsandimneedles\nwoohoowellilieandimeasyallthetimebutimneversurewhyineedyoupleasedtomeetyou\n') == '-1\n'
    assert solve('hhhhhhh\nhhhhhhh\n') == '1\n1 7\n'
    assert solve('mmjmmmjjmjmmmm\njmjmjmmjmmjjmj\n') == '4\n8 11\n3 5\n3 5\n7 10\n'
    assert solve('mmlmllmllmlmlllmmmlmmmllmmlm\nzllmlllmlmmmllmmlllmllmlmlll\n') == '-1\n'
    assert solve('klllklkllllkllllllkklkkkklklklklllkkkllklkklkklkllkllkkk\npkkkkklklklkkllllkllkkkllkkklkkllllkkkklllklllkllkklklll\n') == '-1\n'
    assert solve('bcbbbccccbbbcbcccccbcbbbccbbcccccbcbcbbcbcbccbbbccccbcccbcbccccccccbcbcccccccccbcbbbccccbbccbcbbcbbccccbbccccbcb\nycccbcbccbcbbcbcbcbcbbccccbccccccbbcbcbbbccccccccccbcccbccbcbcbcbbbcccbcbbbcbccccbcbcbbcbccbbccbcbbcbccccccccccb\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
