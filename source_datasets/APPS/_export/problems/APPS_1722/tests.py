import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\njorge\njose\noscar\njerry\n') == '1\n'
    assert solve('7\nkambei\ngorobei\nshichiroji\nkyuzo\nheihachi\nkatsushiro\nkikuchiyo\n') == '2\n'
    assert solve('5\nmike\nmike\nmike\nmike\nmike\n') == '4\n'
    assert solve('10\nnr\nbifiedubnohaektjox\nzxghhzkwfpbsmfsrvzry\njkv\nqppaqotfnqkogvsxyphj\ngjewi\ndzonunipvwclfwfngx\niwu\nzafueotqtrbntjy\nnvp\n') == '0\n'
    assert solve('1\nnrkbi\n') == '0\n'
    assert solve('5\nmrkbifiedu\nmohaektjox\ngxghhzkwfp\nmmfsrvzr\nmjkvyqppaq\n') == '2\n'
    assert solve('20\ngrkbifiedu\ngohaektjox\nyxghhzkwfp\ngmfsrvzr\njjkvyqppaq\nmfnqko\nysxyphjvgj\njixdzo\nynipv\nilfwfngxa\ngutza\ngeotqtrb\ngjytnvppb\nmyllmkvnot\njafckw\njfccigs\njwabzf\nmjzeoxrui\ngctsja\nyvxpeybbh\n') == '16\n'
    assert solve('20\nmrkbifiedu\nmohaektjox\ngxghhzkwfp\nmmfsrvzr\nmjkvyqppaq\nmfnqko\nmsxyphjvgj\nmixdzo\nmnipv\nglfwfngxa\nmutza\nmeotqtrb\nmjytnvppb\ngyllmkvnot\ngafckw\nmfccigs\nmwabzf\nmjzeoxrui\ngctsja\nmvxpeybbh\n') == '53\n'
    assert solve('20\ngrkbifiedubnohaektjo\nizxghhzkwfpbsmfsrvzr\njjkvyqppaqotfnqkogvs\ngphjvgjewixdzonunipv\nilfwfngxaiwutzafueot\nirbntjytnvppbgyyllmk\njotpbafckwsufccigskt\njbzfmhjzeoxruiebctsj\nijvxpeybbhrezjuajkkp\njdqriujmuvcvphlcsxfm\nykwqjokeljlnyqpirlvp\nyhcczukakwarzzloccim\nmmygnzejmxmoksmsmnbq\ngzewloxwkwjrexgyiuwn\niacxcpwuwbvioohpndwm\nimkqihzucgjorhpukjjg\nmppnjejitmrbcckatznf\nmvqcunhdhjierflnmwld\njxoemcuqxabbzeqhlizr\nyscbwlaumgkbkpsxenpz\n') == '13\n'
    assert solve('20\nnrkbifiedubnohaekt\noxyzxghhzkwfpbsm\nsrvzrywjkvyqppaqot\nnqkogvsxyphjvgje\nixdzonunipvwcl\nwfngxaiwutzaf\neotqtrbntjytnvpp\ngyyllmkvnotpbafc\nwsufccigsktwabzfmh\nzeoxruiebctsjal\nvxpeybbhrezjuajkkp\nedqriujmuvc\nphlcsxfmrikw\njokeljlnyq\nirlvpahhcczukakwarzz\noccimzwmygnzejmxmo\nsmsmnbqmozewloxwk\njrexgyiuwntaacxc\nwuwbvioohpndwmnfmk\nihzucgjorhpukjj\n') == '2\n'
    assert solve('100\nm\ng\nm\nm\nm\ng\ng\nm\ng\nm\ng\ng\ng\nm\ng\ng\ng\nm\nm\nm\ng\nm\ng\ng\ng\nm\ng\ng\ng\ng\nm\ng\ng\nm\ng\ng\nm\nm\ng\nm\nm\nm\ng\ng\ng\ng\nm\nm\nm\nm\nm\ng\ng\ng\nm\nm\nm\nm\ng\ng\ng\nm\ng\nm\nm\ng\ng\ng\nm\ng\ng\ng\ng\nm\ng\ng\nm\ng\ng\ng\nm\ng\nm\nm\nm\nm\ng\ng\ng\ng\ng\nm\nm\ng\ng\nm\ng\nm\nm\nm\n') == '1213\n'
    assert solve('6\nyou\nare\na\nvery\ncurious\nindividual\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
