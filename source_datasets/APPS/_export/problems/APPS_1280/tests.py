import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('ababab\n01000000000000000000000000\n1\n') == '5\n'
    assert solve('acbacbacaa\n00000000000000000000000000\n2\n') == '8\n'
    assert solve('a\n00000000000000000000000000\n0\n') == '0\n'
    assert solve('aaaa\n00000000000000000000000000\n0\n') == '0\n'
    assert solve('aaaaaa\n00000000000000000000000000\n1\n') == '1\n'
    assert solve('bbbbbbbbba\n01000000000000000000000000\n0\n') == '9\n'
    assert solve('bbbbbbbbba\n10000000000000000000000000\n0\n') == '1\n'
    assert solve('kqdwdulmgvugvbl\n00101010100100100101101110\n13\n') == '114\n'
    assert solve('acehqnrtuwaealwbqufdmizce\n10000110100000010011101101\n16\n') == '316\n'
    assert solve('yqahbyyoxltryqdmvenemaqnbakglgqolxnaifnqtoclnnqiab\n11000001000110100111100001\n41\n') == '1243\n'
    assert solve('dykhvzcntljuuoqghptioetqnfllwekzohiuaxelgecabvsbibgqodqxvyfkbyjwtgbyhvssntinkwsinwsmalusiwnjmtcoovfj\n10001111101011111101101001\n25\n') == '4420\n'
    assert solve('dcijflpluxgeqlroaktzcujfaaidnrdzgogzhobhsmbwmjpschtvjmivfapddsmxfvlhhgguymgtdjxpiezbnlmnlvdnuaohqskdbcjlyfdrzicflveffvpeyzhwqqdaenbsghuvetpxvqcutjxbelbfzuqpwlfvveebnmkoryxgodpccanzwhziiiumgtwskxhrhwdkwmyreefwmoedcvaokvetcgundyiidsqkolpqkarpszrrmagrfvpnwharotashtwcnrcnhapdwrbltgkpkkmlrpapfizonyttrikh\n11011010101101110101010001\n54\n') == '31658\n'
    assert solve('baababbbaa\n01011100110010100100001111\n7\n') == '41\n'
    assert solve('aaaabaababbbbbbbbbaaabaaabbbababbbbbbabbaaabaabaabaaabaaaabbababbaaaaaaababbaababbabbaabbbabaabbbbababaaabbabbbabaaabbbabbbbbbbbabababaaaaaabaababbbbbaaaaaaaaaaaaaaababbbbabbbbbbababaabbabbbaababaabaaaabbababaaaabaaaaaaabaabaababbbbbbaababbabbaaaababbabbaaaabaaaaaaababbbbabbbbabaaabababaaaabaaaababb\n11011010101101110101010001\n54\n') == '42890\n'
    assert solve('dykhvzcntljuuoqghptioetqnfllwekzohiuaxelgecabvsbibgqodqxvyfkbyjwtgbyhvssntinkwsinwsmalusiwnjmtcoovfj\n11111111111111111111111111\n25\n') == '4967\n'
    assert solve('twnwdluhxf\n00000000000000000000000000\n1\n') == '9\n'
    assert solve('aaaaaaaaaa\n01011100110010100100001111\n7\n') == '7\n'
    assert solve('eoyirpkwgpvvwzaaaaaaaaaaaaaa\n11111111111111111111111111\n1\n') == '312\n'
    assert solve('fwnpwwuzszuryaaaaaaaaaaaaa\n11111111111111111111111111\n1\n') == '269\n'
    assert solve('xnahfslefuigqaaaaaaaaaaaaa\n11111111111111111111111111\n1\n') == '271\n'
    print('OK')

if __name__ == '__main__':
    main()
