import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\nbaabbb\n') == 'bab'
    assert solve('10\nooopppssss\n') == 'oops'
    assert solve('1\nz\n') == 'z'
    assert solve('3\nzww\n') == 'zw'
    assert solve('55\ncooooonnnnttttteeeeeeeeeeeeessssssssttttttttttttttttttt\n') == 'coonteestt'
    assert solve('21\ncoodddeeeecccccoooooo\n') == 'codeco'
    assert solve('55\naaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == 'aaaaaaaaaa'
    assert solve('36\nabbcccddddeeeeeffffffggggggghhhhhhhh\n') == 'abcdefgh'
    print('OK')

if __name__ == '__main__':
    main()
