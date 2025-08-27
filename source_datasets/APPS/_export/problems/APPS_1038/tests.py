import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 4\n') == '5\n'
    assert solve('123 456\n') == '435\n'
    assert solve('123456789012 123456789012\n') == '123456789012\n'
    assert solve('250874886258 260155437540\n') == '260155437541\n'
    assert solve('116600656878 540016401221\n') == '0\n'
    assert solve('16469429916 70896110856\n') == '70896110856\n'
    assert solve('62624746276 247590631209\n') == '1\n'
    assert solve('449425032568 599872999674\n') == '599872999675\n'
    assert solve('229155120092 488132106263\n') == '0\n'
    assert solve('4917728545 146793804400\n') == '150467061584\n'
    assert solve('339795662481 341697428425\n') == '339795662481\n'
    assert solve('296296446697 907693129702\n') == '651394090255\n'
    assert solve('503490755213 840806107487\n') == '503490755212\n'
    assert solve('16123456106 448895583852\n') == '448895583853\n'
    assert solve('510836520186 959483808533\n') == '0\n'
    assert solve('899809181182 920210000030\n') == '920210000030\n'
    assert solve('164832433246 768987213491\n') == '1\n'
    assert solve('134790835719 364953337216\n') == '324718891911\n'
    assert solve('200540339683 910887789549\n') == '200540339682\n'
    assert solve('754345447407 803254260530\n') == '88714861788\n'
    print('OK')

if __name__ == '__main__':
    main()
