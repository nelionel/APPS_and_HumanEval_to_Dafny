import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('akasaka\n') == 'Yes\n'
    assert solve('level\n') == 'No\n'
    assert solve('atcoder\n') == 'No\n'
    assert solve('qqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqq\n') == 'Yes\n'
    assert solve('ddd\n') == 'Yes\n'
    assert solve('asdfghjkkjhgfdsawasdfghjkkjhgfdsw\n') == 'No\n'
    assert solve('abcdefghijklmnnmlkjihgfedcbazabcdefghijklmonmlkjihgfedcba\n') == 'No\n'
    assert solve('gvg\n') == 'Yes\n'
    assert solve('xgpuamkkmaupgxxxgpuamkkmaupgx\n') == 'Yes\n'
    assert solve('kszhkbpphykinkezplvfjaqmpmqajfvlpzeknikyhppbkhzskokszhkbpphykinkezplvfjaqmpmqajfvlpzeknikyhppbkhzsk\n') == 'Yes\n'
    assert solve('odotkrjzrimlvumuarenexcffcxeneraumuvlmirzjrktodoyodotkrjzrimlvumuarenexcffcxeneraumuvlmirzjrktodo\n') == 'Yes\n'
    assert solve('ceecbceec\n') == 'Yes\n'
    assert solve('eurgvjyospdhvuuvhdpsoyjvgrueyeurgvjyospdhvuuvhdpsoyjvgrue\n') == 'Yes\n'
    assert solve('avtvnrdyluacvrayggwnpnzidiznpnwggyarvcaulydrnvtvfjfvtvnrdyluacvrayggwnpnzidiznpnwggyarvcaulydrnvtvf\n') == 'No\n'
    assert solve('fyervjaoalcgxovldqfzaoraaroazfqdlvoxgcaaoajvreyfhfyervjaoalcgxovldqfzaoraaroazfqdlvoxgclaoajvreyf\n') == 'No\n'
    assert solve('igyojknviataivnkjoygizigyojknviaaaivnkjoygi\n') == 'No\n'
    assert solve('ccxmm\n') == 'No\n'
    assert solve('lvovafhjppjhfavovlthvshyfiqqqqifyhsvh\n') == 'No\n'
    assert solve('qbxjjmqngqjhwkcexeexeckwhjqgnqmjjxbqxcmdkmzakbzrkjwqdyuuydqwjkrzbkazmkdmc\n') == 'No\n'
    assert solve('dvoossjoatryxmbwxbwexnagmaygzyfnzpqftobtaotuayautoatbotfqpznfyzgyamganxewbxwbmxyrtaojssoovd\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
