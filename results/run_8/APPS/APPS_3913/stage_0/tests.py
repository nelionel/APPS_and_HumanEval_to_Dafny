import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\na**d\n2\nabcd\nacbd\n') == '2\n'
    assert solve('5\nlo*er\n2\nlover\nloser\n') == '0\n'
    assert solve('3\na*a\n2\naaa\naba\n') == '1\n'
    assert solve('1\n*\n1\na\n') == '1\n'
    assert solve('1\n*\n1\nz\n') == '1\n'
    assert solve('1\n*\n2\na\nz\n') == '0\n'
    assert solve('2\n**\n1\naa\n') == '1\n'
    assert solve('2\n**\n1\nfx\n') == '2\n'
    assert solve('2\n**\n2\nfx\nab\n') == '0\n'
    assert solve('2\n**\n2\nfx\naf\n') == '1\n'
    assert solve('2\na*\n2\naa\nab\n') == '1\n'
    assert solve('4\na*b*\n2\nabbc\nadbd\n') == '1\n'
    assert solve('4\na*b*\n3\nabbc\nadbd\nacbe\n') == '0\n'
    assert solve('4\na*b*\n3\nabbc\nadbd\nacbd\n') == '1\n'
    assert solve('3\n***\n2\naaa\nbbb\n') == '0\n'
    assert solve('3\n***\n2\naab\nabb\n') == '2\n'
    assert solve('3\n*a*\n4\naaa\ncac\naab\nbaa\n') == '1\n'
    assert solve('10\n**********\n10\nmvsthotcmi\nhmivtctsmo\nmmcostthiv\ntmomihtsvc\nmottsivmch\nhtomvcsmit\nsvhmotmcti\nmitotmvhcs\nvomcttmish\ncmostitvmh\n') == '8\n'
    assert solve('20\n********************\n1\nlaizpfbafxrugjcytfbs\n') == '16\n'
    assert solve('50\n**************************************************\n1\nqgaeytghzvvtgeitpovqozyclectzcohivbggudhiylaecbdzq\n') == '17\n'
    print('OK')

if __name__ == '__main__':
    main()
