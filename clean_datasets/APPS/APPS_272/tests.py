import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('helloworld\nehoolwlroz\n') == '3\nh e\nl o\nd z\n'
    assert solve('hastalavistababy\nhastalavistababy\n') == '0\n'
    assert solve('merrychristmas\nchristmasmerry\n') == '-1\n'
    assert solve('kusyvdgccw\nkusyvdgccw\n') == '0\n'
    assert solve('bbbbbabbab\naaaaabaaba\n') == '1\nb a\n'
    assert solve('zzzzzzzzzzzzzzzzzzzzz\nqwertyuiopasdfghjklzx\n') == '-1\n'
    assert solve('accdccdcdccacddbcacc\naccbccbcbccacbbdcacc\n') == '1\nd b\n'
    assert solve('giiibdbebjdaihdghahccdeffjhfgidfbdhjdggajfgaidadjd\ngiiibdbebjdaihdghahccdeffjhfgidfbdhjdggajfgaidadjd\n') == '0\n'
    assert solve('gndggadlmdefgejidmmcglbjdcmglncfmbjjndjcibnjbabfab\nfihffahlmhogfojnhmmcflkjhcmflicgmkjjihjcnkijkakgak\n') == '5\ng f\nn i\nd h\ne o\nb k\n'
    assert solve('ijpanyhovzwjjxsvaiyhchfaulcsdgfszjnwtoqbtaqygfmxuwvynvlhqhvmkjbooklxfhmqlqvfoxlnoclfxtbhvnkmhjcmrsdc\nijpanyhovzwjjxsvaiyhchfaulcsdgfszjnwtoqbtaqygfmxuwvynvlhqhvmkjbooklxfhmqlqvfoxlnoclfxtbhvnkmhjcmrsdc\n') == '0\n'
    assert solve('ab\naa\n') == '-1\n'
    assert solve('a\nz\n') == '1\na z\n'
    assert solve('zz\nzy\n') == '-1\n'
    assert solve('as\ndf\n') == '2\na d\ns f\n'
    assert solve('abc\nbca\n') == '-1\n'
    assert solve('rtfg\nrftg\n') == '1\nt f\n'
    assert solve('y\ny\n') == '0\n'
    assert solve('qwertyuiopasdfghjklzx\nzzzzzzzzzzzzzzzzzzzzz\n') == '-1\n'
    assert solve('qazwsxedcrfvtgbyhnujmik\nqwertyuiasdfghjkzxcvbnm\n') == '-1\n'
    assert solve('aaaaaa\nabcdef\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
