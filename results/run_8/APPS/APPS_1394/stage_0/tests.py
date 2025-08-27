import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('aaaaa\n') == 'aaaaa\n'
    assert solve('aacaababc\n') == ':(\n'
    assert solve('ababacacbbcc\n') == 'ababacac\n'
    assert solve('baba\n') == ':(\n'
    assert solve('keke\n') == 'ke\n'
    assert solve('aabbb\n') == ':(\n'
    assert solve('a\n') == 'a\n'
    assert solve('b\n') == ':(\n'
    assert solve('keumiataaaaaznatbaawaaahebaaftaakaammcaeaihadapagaaaabaaacaxaaauaahwlydqnacamhpitahaamamaazaiohaaaaakeumitzntbwhebftkmmceihdpgbcxuhwlydqncmhpithmmzioh\n') == 'keumiataaaaaznatbaawaaahebaaftaakaammcaeaihadapagaaaabaaacaxaaauaahwlydqnacamhpitahaamamaazaiohaaaaa\n'
    assert solve('lywsaaaaauvranaraalaazeaaaaataapapmiabsqaajaaaaaakaagoaawsnanaaraaagataxmbatarkaahbgzmaavaaayjnxxraxlywsuvrnrlzetppmibsqjkgowsnnrgtxmbrkhbgzmvyjnxxrx\n') == ':(\n'
    assert solve('rafanhaaeaaxeuavbpaagaaaamdetmaoaaactaagacaaszzaaoaagaxaavaecaaasaaoagnaaxvfvvcaaaaakacaajaunarastdarfnhexeuvbpgmdetmoctgcszzogxvecsogxvfvvckcjunrstd\n') == ':(\n'
    assert solve('aaautkayaeaaatyogasaavnkkoaaaaoaaoipvaaaafamaajaaajmadagaaxaapoaaaiadvyvtpagbnacadtbamahwsaraaaaaaxautkyetyogsvnkkoooipvfmjjmgxpoidvhvtpgbncdtbmywsrx\n') == ':(\n'
    assert solve('zaaattaxfitaaaaolnaihkakrteiqaffaaaacalaaavyaaaqawalaakaiszazakaaawshuaaaaaaaamezsarhaaacaakajehadaazttxfitolnihkkrteiqffclvyqwlkiszzwshumezsrhckjehd\n') == ':(\n'
    assert solve('aeaaaaravazyzaadwaarzajaaawvcakaanbparauaoaaamsmjaaaayaylhaaaxegasgaaaipaakalaspkbaaaaazfacaaafzypraervzyzdwrzjwvcknbpruomsmjyylhxegsgipklspkbzfcfzypr\n') == 'aeaaaaravazyzaadwaarzajaaawvcakaanbparauaoaaamsmjaaaayaylhaaaxegasgaaaipaakalaspkbaaaaazfacaaafzypra\n'
    assert solve('baaab\n') == 'baaa\n'
    assert solve('abbba\n') == ':(\n'
    assert solve('abbbb\n') == 'abb\n'
    assert solve('abbaacdbbcd\n') == 'abbaacd\n'
    print('OK')

if __name__ == '__main__':
    main()
