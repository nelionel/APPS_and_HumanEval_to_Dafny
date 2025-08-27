import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1900:01:01\n2038:12:31\n') == '50768\n'
    assert solve('1996:03:09\n1991:11:12\n') == '1579\n'
    assert solve('1999:12:31\n2000:02:29\n') == '60\n'
    assert solve('1903:09:27\n1988:06:15\n') == '30943\n'
    assert solve('1913:11:14\n1901:05:11\n') == '4570\n'
    assert solve('1915:01:01\n2007:07:01\n') == '33784\n'
    assert solve('1925:07:15\n2010:06:22\n') == '31023\n'
    assert solve('1935:10:08\n1923:01:07\n') == '4657\n'
    assert solve('1986:08:24\n1926:04:13\n') == '22048\n'
    assert solve('1932:11:18\n2028:09:25\n') == '35010\n'
    assert solve('1942:06:04\n1982:12:29\n') == '14818\n'
    assert solve('1993:08:25\n1985:02:16\n') == '3112\n'
    assert solve('1954:06:30\n1911:05:04\n') == '15763\n'
    assert solve('2005:08:01\n1963:08:23\n') == '15319\n'
    assert solve('2015:10:17\n1966:07:12\n') == '17994\n'
    assert solve('2025:08:10\n2018:09:03\n') == '2533\n'
    assert solve('2027:07:31\n1945:04:06\n') == '30066\n'
    assert solve('2037:05:16\n1996:03:11\n') == '15041\n'
    assert solve('1949:07:09\n1901:10:24\n') == '17425\n'
    assert solve('2028:04:11\n1931:09:01\n') == '35287\n'
    print('OK')

if __name__ == '__main__':
    main()
