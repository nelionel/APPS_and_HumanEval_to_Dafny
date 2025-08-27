import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 2\nabacaba\na b\n') == '12\n'
    assert solve('10 3\nsadfaasdda\nf a d\n') == '21\n'
    assert solve('7 1\naaaaaaa\nb\n') == '0\n'
    assert solve('200 13\nvgfjhgkgwkftaeqejmbgildembgxdbskxfndwmcckjfkbeekxkgakmcjhclqsecpnkaigcxxhfghgegfadjktckftdhtifriemfifakygoesjfginnddjjklwiwlbjsgftwhtjdxmcadpvhaeddxwnmguwhetwbmffbmvdvuhecgjckddrbikgwkrfwfhdhqolidgkfm\na b c d e f g h i j k l m\n') == '578\n'
    assert solve('200 13\nqownuutwuwqnrxxtnlvnqtroztwpnvunynwrzzpsotnrqwxqstxnnzosszovtznquvxwvunpvxqzvyrwxwpxvxnnzzuzarepcqxzrseqqorwpuntzvwqnwuvvuygnpgrrznvootrtcvtxnoowywptwzvwrqwpxusuxqznvoqpnxsrquuzorkxvuwvpxyntrqywqvotuf\na b c d e f g h i j k l m\n') == '10\n'
    assert solve('200 13\nuzqrruuwunntqnotxvtyzoqooznonqyvrpnzppvtowswpyvutsyynrrsozsswrnnzsxwrqrwuqwswxnxyxwqqsssoqvoortnxvtswtuxywnrnzutstvnqyutptxxtrzvxuwxstqqqvztqtnzrynwzuvosonnvquvpxunwpstpxvuqropxynytvvsxxsvuzvsusysrxpx\na b c d e f g h i j k l m\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
