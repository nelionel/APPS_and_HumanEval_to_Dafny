import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('12\ntoosmallword\n') == 'NO\n'
    assert solve('35\nTheQuickBrownFoxJumpsOverTheLazyDog\n') == 'YES\n'
    assert solve('1\na\n') == 'NO\n'
    assert solve('26\nqwertyuiopasdfghjklzxcvbnm\n') == 'YES\n'
    assert solve('26\nABCDEFGHIJKLMNOPQRSTUVWXYZ\n') == 'YES\n'
    assert solve('48\nthereisasyetinsufficientdataforameaningfulanswer\n') == 'NO\n'
    assert solve('30\nToBeOrNotToBeThatIsTheQuestion\n') == 'NO\n'
    assert solve('30\njackdawslovemybigsphinxofquarz\n') == 'NO\n'
    assert solve('31\nTHEFIVEBOXINGWIZARDSJUMPQUICKLY\n') == 'YES\n'
    assert solve('26\naaaaaaaaaaaaaaaaaaaaaaaaaa\n') == 'NO\n'
    assert solve('26\nMGJYIZDKsbhpVeNFlquRTcWoAx\n') == 'YES\n'
    assert solve('26\nfWMOhAPsbIVtyUEZrGNQXDklCJ\n') == 'YES\n'
    assert solve('26\nngPMVFSThiRCwLEuyOAbKxQzDJ\n') == 'YES\n'
    assert solve('25\nnxYTzLFwzNolAumjgcAboyxAj\n') == 'NO\n'
    assert solve('26\npRWdodGdxUESvcScPGbUoooZsC\n') == 'NO\n'
    assert solve('66\nBovdMlDzTaqKllZILFVfxbLGsRnzmtVVTmqiIDTYrossLEPlmsPrkUYtWEsGHVOnFj\n') == 'NO\n'
    assert solve('100\nmKtsiDRJypUieHIkvJaMFkwaKxcCIbBszZQLIyPpCDCjhNpAnYFngLjRpnKWpKWtGnwoSteeZXuFHWQxxxOpFlNeYTwKocsXuCoa\n') == 'YES\n'
    assert solve('26\nEoqxUbsLjPytUHMiFnvcGWZdRK\n') == 'NO\n'
    assert solve('26\nvCUFRKElZOnjmXGylWQaHDiPst\n') == 'NO\n'
    assert solve('26\nWtrPuaHdXLKJMsnvQfgOiJZBEY\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
