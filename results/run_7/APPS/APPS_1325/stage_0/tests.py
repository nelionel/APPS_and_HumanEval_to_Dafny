import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8 3\naeabcaez\n') == '6\n'
    assert solve('8 3\nabcddcbb\n') == '3\n'
    assert solve('4 4\nrkoa\n') == '14\n'
    assert solve('39 30\nyehuqwaffoiyxhkmdipxroolhahbhzprioobxfy\n') == '138\n'
    assert solve('40 23\nvwjzsgpdsopsrpsyccavfkyyahdgkmdxrquhcplw\n') == '169\n'
    assert solve('10 5\nabcdeedcba\n') == '0\n'
    assert solve('5 5\npjfjb\n') == '12\n'
    assert solve('57 9\nibkypcbtpdlhhpmghwrmuwaqoqxxexxqoqawumrwhgmphhldixezvfpqh\n') == '55\n'
    assert solve('10 6\nabcdefdcba\n') == '1\n'
    assert solve('167 152\nvqgjxbuxevpqbpnuyxktgpwdgyebnmrxbnitphshuloyykpgxakxadtguqskmhejndzptproeabnlvfwdyjiydfrjkxpvpbzwutsdpfawwcqqqirxwlkrectlnpdeccaoqetcaqcvyjtfoekyupvbsoiyldggycphddecbf\n') == '666\n'
    assert solve('93 61\nuecrsqsoylbotwcujcsbjohlyjlpjsjsnvttpytrvztqtkpsdcrvsossimwmglumwzpouhaiqvowthzsyonxjjearhniq\n') == '367\n'
    assert solve('63 4\nwzxjoumbtneztzheqznngprtcqjvawcycwavjqctrpgnnzqehztzentbmuojxzw\n') == '0\n'
    assert solve('85 19\nblkimwzicvbdkwfodvigvmnujnotwuobkjvugbtaseebxvdiorffqnhllwtwdnfodkuvdofwkdbvcizwmiklb\n') == '187\n'
    assert solve('198 3\ntuxqalctjyegbvouezfiqoeoazizhmjhpcmvyvjkyrgxkeupwcmvzcosdrrfgtdmxwfttxjxsbaspjwftgpnvsfyfqsrmyjmypdwonbzwsftepwtjlgbilhcsqyfzfzrfvrvfqiwoemthwvqptqnflqqspvqrnmvucnspexpijnivqpavqxjyucufcullevaedlvut\n') == '692\n'
    assert solve('46 29\nxxzkzsxlyhotmfjpptrilatgtqpyshraiycmyzzlrcllvu\n') == '168\n'
    assert solve('1 1\na\n') == '0\n'
    assert solve('2 2\nat\n') == '7\n'
    assert solve('10 4\nabcddddcef\n') == '11\n'
    assert solve('8 8\naccedcba\n') == '5\n'
    assert solve('1 1\nd\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
