import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('wjmzbmr\n') == 'CHAT WITH HER!\n'
    assert solve('xiaodao\n') == 'IGNORE HIM!\n'
    assert solve('sevenkplus\n') == 'CHAT WITH HER!\n'
    assert solve('pezu\n') == 'CHAT WITH HER!\n'
    assert solve('wnemlgppy\n') == 'CHAT WITH HER!\n'
    assert solve('zcinitufxoldnokacdvtmdohsfdjepyfioyvclhmujiqwvmudbfjzxjfqqxjmoiyxrfsbvseawwoyynn\n') == 'IGNORE HIM!\n'
    assert solve('qsxxuoynwtebujwpxwpajitiwxaxwgbcylxneqiebzfphugwkftpaikixmumkhfbjiswmvzbtiyifbx\n') == 'CHAT WITH HER!\n'
    assert solve('qwbdfzfylckctudyjlyrtmvbidfatdoqfmrfshsqqmhzohhsczscvwzpwyoyswhktjlykumhvaounpzwpxcspxwlgt\n') == 'IGNORE HIM!\n'
    assert solve('nuezoadauueermoeaabjrkxttkatspjsjegjcjcdmcxgodowzbwuqncfbeqlhkk\n') == 'IGNORE HIM!\n'
    assert solve('lggvdmulrsvtuagoavstuyufhypdxfomjlzpnduulukszqnnwfvxbvxyzmleocmofwclmzz\n') == 'IGNORE HIM!\n'
    assert solve('tgcdptnkc\n') == 'IGNORE HIM!\n'
    assert solve('wvfgnfrzabgibzxhzsojskmnlmrokydjoexnvi\n') == 'IGNORE HIM!\n'
    assert solve('sxtburpzskucowowebgrbovhadrrayamuwypmmxhscrujkmcgvyinp\n') == 'IGNORE HIM!\n'
    assert solve('pjqxhvxkyeqqvyuujxhmbspatvrckhhkfloottuybjivkkhpyivcighxumavrxzxslfpggnwbtalmhysyfllznphzia\n') == 'IGNORE HIM!\n'
    assert solve('fpellxwskyekoyvrfnuf\n') == 'CHAT WITH HER!\n'
    assert solve('xninyvkuvakfbs\n') == 'IGNORE HIM!\n'
    assert solve('vnxhrweyvhqufpfywdwftoyrfgrhxuamqhblkvdpxmgvphcbeeqbqssresjifwyzgfhurmamhkwupymuomak\n') == 'CHAT WITH HER!\n'
    assert solve('kmsk\n') == 'IGNORE HIM!\n'
    assert solve('lqonogasrkzhryjxppjyriyfxmdfubieglthyswz\n') == 'CHAT WITH HER!\n'
    assert solve('ndormkufcrkxlihdhmcehzoimcfhqsmombnfjrlcalffq\n') == 'CHAT WITH HER!\n'
    print('OK')

if __name__ == '__main__':
    main()
