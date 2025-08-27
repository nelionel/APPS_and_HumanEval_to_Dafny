import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n6 3 1 0 0 0\n') == 'aaabbc\n'
    assert solve('4\n4 0 0 0\n') == 'abcd\n'
    assert solve('1\n1\n') == 'a\n'
    assert solve('5\n5 0 0 0 0\n') == 'abcde\n'
    assert solve('10\n10 8 7 6 5 4 3 2 1 0\n') == 'aaaaaaaaab\n'
    assert solve('20\n20 16 12 8 5 2 1 0 0 0 0 0 0 0 0 0 0 0 0 0\n') == 'aaaaaaabbbbbcccccddd\n'
    assert solve('99\n99 26 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n') == 'aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstu\n'
    assert solve('200\n200 180 160 140 122 106 92 79 69 60 52 45 38 32 26 20 14 8 4 2 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n') == 'aaaaaaaaaaaaaaaaaaaabbbbbbbbbbbbbbbbbbbbccccccccccccccccccddddddddddddddddddeeeeeeeeeeeeeeeeefffffffffffffffffgggggggggggghhhhhhhhhhiiiiiiiiijjjjjjjjkkkkkkklllllllmmmmmmmnnnnnnooooopppppqqqqrrrrsssttt\n'
    print('OK')

if __name__ == '__main__':
    main()
