import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\naab\nccb\n') == '6\n'
    assert solve('1\nZ\nZ\n') == '3\n'
    assert solve('52\nRvvttdWIyyPPQFFZZssffEEkkaSSDKqcibbeYrhAljCCGGJppHHn\nRLLwwdWIxxNNQUUXXVVMMooBBaggDKqcimmeYrhAljOOTTJuuzzn\n') == '958681902\n'
    assert solve('1\nX\nX\n') == '3\n'
    assert solve('20\nqqhhYOayyfmrooRKKWWZ\nSSeeYOaNNfmrggRCCMMZ\n') == '6912\n'
    assert solve('30\nqrwwcooUGDDIflZVVbbFaittmRKPPv\nqrOOcQQUGHHIflZNNBBFaiuumRKTTv\n') == '294912\n'
    assert solve('50\npwwDDFmmHHBIIXXSSiiyncxxRdLggPssAATTukkfCNqqVVWWEb\npooYYFllvvBaattjjOOyncJJRdLUUPrrQQhhuZZfCNKKeeGGEb\n') == '934917625\n'
    assert solve('52\nLLJngjjWwrKFFqcXNNYYaaGiimDtlsuuCTTyppVkkfobOOvxxAAU\nIIJnghhWwrKRRqcXZZQQddGMMmDtlsPPCeeyzzVSSfobHHvBBEEU\n') == '358954489\n'
    assert solve('30\nDHOMJzzmmlAAPeZdggRGnqCCwwLLXX\nDHOMJccWWlxxPeZdffRGnqppKKrrvv\n') == '3981312\n'
    assert solve('50\nXXbbLzHHkkOFGGfgtdjWWmiiqqQQEsRSZZeeVVCCYYpooKKvcl\nMMuuLzPPnnOFJJfgtdjUUmyyIIBBEsRShhAAaaTTwwpNNrrvcl\n') == '479340951\n'
    assert solve('52\nLjjdKKEEuhhUUggvvJTYYOeeHHMrrppWWRttmooqqffaCBGGQVzD\nLnndbbAAuXXZZxxNNJTyyOSSPPMccIIiiRllmFFwwkkaCBssQVzD\n') == '934917625\n'
    assert solve('30\nkkwYcyhCCgddAAvDDQiiSSpooPlWJJ\nbbwYcyheegMMOOvHHQjjffpXXPlWTT\n') == '221184\n'
    assert solve('50\nxOuunbbcAWYZZffPtRRppQlBBFNrraKwwesUUTzIMkkVEEGGXX\nxOoonvvcAWYggSSPtqqDDQlCCFNyyaKHHesjjTzIMiiVddhhLL\n') == '19215865\n'
    assert solve('52\njjUUkkqbbNQrYYZEOOBvvnnKKcSSVVffwIIHHRRdGGTTMMiiaauJ\nppyyooqxxNQrssZEllBLLAAzzcDDFFmmwCCeePPdWWggttXXhhuJ\n') == '530346966\n'
    assert solve('2\nrT\nrT\n') == '6\n'
    assert solve('30\neezllASSfYYjksstWdyynMMGGTZciK\nrrzXXAFFfoojkBBtWdQQnaavvTZciK\n') == '147456\n'
    assert solve('50\nGGJTYYsjmmbVVNNrxxzzkkuuvROdMSSAUyyCllLLWiiDahHQQg\nooJTIIsjZZbffwwrttqqeeppvROdMXXAUEECccnnWBBDahHFFg\n') == '764411904\n'
    assert solve('52\nNNrpMMatuOOQQGGbSSjjooPPqDDnffiiTTxxchhzCCvwwHHlWggk\nVVrpFFatussddXXbEEZZIIBBqmmnLLJJRRyycYYzeevKKAAlWUUk\n') == '967458816\n'
    assert solve('2\nxj\nxj\n') == '6\n'
    assert solve('2\nEE\nCC\n') == '6\n'
    print('OK')

if __name__ == '__main__':
    main()
