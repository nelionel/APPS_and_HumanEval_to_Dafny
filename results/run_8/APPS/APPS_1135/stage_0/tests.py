import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\nlogva\n') == 'volga\n'
    assert solve('2\nno\n') == 'no\n'
    assert solve('4\nabba\n') == 'baba\n'
    assert solve('51\nkfsmpaeviowvkdbuhdagquxxqniselafnfbrgbhmsugcbbnlrvv\n') == 'vlbcumbrfflsnxugdudvovamfkspeiwkbhaqxqieanbghsgbnrv\n'
    assert solve('1\nw\n') == 'w\n'
    assert solve('2\ncb\n') == 'cb\n'
    assert solve('3\nqok\n') == 'oqk\n'
    assert solve('4\naegi\n') == 'gaei\n'
    assert solve('5\noqquy\n') == 'uqoqy\n'
    assert solve('6\nulhpnm\n') == 'nhulpm\n'
    assert solve('7\nijvxljt\n') == 'jxjivlt\n'
    assert solve('8\nwwmiwkeo\n') == 'ewmwwiko\n'
    assert solve('9\ngmwqmpfow\n') == 'opqmgwmfw\n'
    assert solve('10\nhncmexsslh\n') == 'lsechnmxsh\n'
    assert solve('20\nrtcjbjlbtjfmvzdqutuw\n') == 'uudvftlbcrtjjbjmzqtw\n'
    assert solve('21\ngjyiqoebcnpsdegxnsauh\n') == 'usxesnboijgyqecpdgnah\n'
    assert solve('30\nudotcwvcwxajkadxqvxvwgmwmnqrby\n') == 'bqmmwxqdkawvcoudtwcxjaxvvgwnry\n'
    assert solve('31\nipgfrxxcgckksfgexlicjvtnhvrfbmb\n') == 'mfvnvclefkccxfpigrxgksgxijthrbb\n'
    assert solve('50\nwobervhvvkihcuyjtmqhaaigvahheoqleromusrartldojsjvy\n') == 'vsolrruoeqehviaqtycivhrbwoevvkhujmhagaholrmsatdjjy\n'
    assert solve('200\nhvayscqiwpcfykibwyudkzuzdkgqqvbnrfeupjefevlvojngmlcjwzijrkzbsaovabkvvwmjgoonyhuiphwmqdoiuueuyqtychbsklflnvghipdgaxhuhiiqlqocpvhldgvnsrtcwxpidrjffwvwcirluyyxzxrglheczeuouklzkvnyubsvgvmdbrylimztotdbmjph\n') == 'pmdoziybmgsunkluuzelrzyurcvfjdpwtsvdhpolihhadignfkbctyeuoqwpuyogmvkaoszriwcmnoleeperbqgdukuwiycwqsahvycipfkbydzzkqvnfujfvvjgljzjkbavbvwjonhihmdiuuqyhsllvhpgxuiqqcvlgnrcxirfwwilyxxghceokzvybvvdrlmttbjh\n'
    print('OK')

if __name__ == '__main__':
    main()
