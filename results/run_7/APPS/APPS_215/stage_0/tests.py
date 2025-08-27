import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('11\naaaaBaabAbA\n') == '2\n'
    assert solve('12\nzACaAbbaazzC\n') == '3\n'
    assert solve('3\nABC\n') == '0\n'
    assert solve('1\na\n') == '1\n'
    assert solve('2\naz\n') == '2\n'
    assert solve('200\nXbTJZqcbpYuZQEoUrbxlPXAPCtVLrRExpQzxzqzcqsqzsiisswqitswzCtJQxOavicSdBIodideVRKHPojCNHmbnrLgwJlwOpyrJJIhrUePszxSjJGeUgTtOfewPQnPVWhZAtogRPrJLwyShNQaeNsvrJwjuuBOMPCeSckBMISQzGngfOmeyfDObncyeNsihYVtQbSEh\n') == '8\n'
    assert solve('2\nAZ\n') == '0\n'
    assert solve('28\nAabcBabcCBNMaaaaabbbbbcccccc\n') == '3\n'
    assert solve('200\nrsgraosldglhdoorwhkrsehjpuxrjuwgeanjgezhekprzarelduuaxdnspzjuooguuwnzkowkuhzduakdrzpnslauejhrrkalwpurpuuswdgeadlhjwzjgegwpknepazwwleulppwrlgrgedlwdzuodzropsrrkxusjnuzshdkjrxxpgzanzdrpnggdwxarpwohxdepJ\n') == '17\n'
    assert solve('1\nk\n') == '1\n'
    assert solve('1\nH\n') == '0\n'
    assert solve('2\nzG\n') == '1\n'
    assert solve('2\ngg\n') == '1\n'
    assert solve('2\nai\n') == '2\n'
    assert solve('20\npEjVrKWLIFCZjIHgggVU\n') == '1\n'
    assert solve('20\niFSiiigiYFSKmDnMGcgM\n') == '2\n'
    assert solve('20\nedxedxxxCQiIVmYEUtLi\n') == '3\n'
    assert solve('20\nprnchweyabjvzkoqiltm\n') == '20\n'
    assert solve('35\nQLDZNKFXKVSVLUVHRTDPQYMSTDXBELXBOTS\n') == '0\n'
    assert solve('35\nbvZWiitgxodztelnYUyljYGnCoWluXTvBLp\n') == '10\n'
    print('OK')

if __name__ == '__main__':
    main()
