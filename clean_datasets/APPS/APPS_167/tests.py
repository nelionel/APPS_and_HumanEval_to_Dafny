import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('hi\nbob\n') == '-\n'
    assert solve('abca\naccepted\n') == 'ac\n'
    assert solve('abacaba\nabcdcba\n') == 'abcba\n'
    assert solve('lo\neuhaqdhhzlnkmqnakgwzuhurqlpmdm\n') == '-\n'
    assert solve('aaeojkdyuilpdvyewjfrftkpcobhcumwlaoiocbfdtvjkhgda\nmlmarpivirqbxcyhyerjoxlslyfzftrylpjyouypvk\n') == 'ouypvk\n'
    assert solve('npnkmawey\nareakefvowledfriyjejqnnaeqheoh\n') == 'a\n'
    assert solve('fdtffutxkujflswyddvhusfcook\nkavkhnhphcvckogqqqqhdmgwjdfenzizrebefsbuhzzwhzvc\n') == 'kvc\n'
    assert solve('abacaba\naa\n') == 'aa\n'
    assert solve('edbcd\nd\n') == 'd\n'
    assert solve('abc\nksdksdsdsnabc\n') == 'abc\n'
    assert solve('abxzxzxzzaba\naba\n') == 'aba\n'
    assert solve('abcd\nzzhabcd\n') == 'abcd\n'
    assert solve('aa\naa\n') == 'aa\n'
    assert solve('test\nt\n') == 't\n'
    assert solve('aa\na\n') == 'a\n'
    assert solve('aaaabbbbaaaa\naba\n') == 'aba\n'
    assert solve('aa\nzzaa\n') == 'aa\n'
    assert solve('zhbt\nztjihmhebkrztefpwty\n') == 'zt\n'
    assert solve('aaaaaaaaaaaaaaaaaaaa\naaaaaaaa\n') == 'aaaaaaaa\n'
    assert solve('abba\naba\n') == 'aba\n'
    print('OK')

if __name__ == '__main__':
    main()
