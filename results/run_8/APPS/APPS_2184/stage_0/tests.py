import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n00110011\n00000111\n11110000\n00011111\n') == 'y\n(y|z)&x\n!x\nx|y&z\n'
    assert solve('1\n11001110\n') == '!y|!z&x\n'
    assert solve('2\n11001110\n01001001\n') == '!y|!z&x\n!(!x&!z|x&z|y)|x&y&z\n'
    assert solve('3\n10001001\n10111011\n10111101\n') == '!y&!z|x&y&z\n!z|y\n!x&!z|!y&x|y&z\n'
    assert solve('4\n11000010\n11000010\n11001110\n10001001\n') == '!x&!y|!z&x&y\n!x&!y|!z&x&y\n!y|!z&x\n!y&!z|x&y&z\n'
    assert solve('5\n01111000\n00110110\n00011100\n01110111\n01010011\n') == '!x&(y|z)|!y&!z&x\n!(x&z)&y|!y&x&z\n!x&y&z|!y&x\ny|z\n!x&z|x&y\n'
    print('OK')

if __name__ == '__main__':
    main()
