import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\naabce\nace\nabacaba\naax\nty\nyyt\n') == '1\n-1\n3\n'
    assert solve('11\na\naaaaaaaaaaa\ncba\nabcabcabcabcabcabcabc\nbvdhsdvlbelrivbhxbhie\nx\nabacabadabacaba\nabacabadabacaba\nabacabadabacaba\nbaabaabcaa\naabab\naaababbbaaaabbab\nt\ny\nu\nu\nabcdefghijk\nkjihgfedcba\nabcdefghijk\nkjihgfdecba\nabb\nababbbbb\n') == '11\n15\n1\n1\n1\n5\n-1\n1\n11\n10\n4\n'
    print('OK')

if __name__ == '__main__':
    main()
