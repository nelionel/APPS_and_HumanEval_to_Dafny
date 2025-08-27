import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\naaa\nbbb\nccb\nddd\n') == '6\n'
    assert solve('6 1\na\na\nb\nb\nc\nc\n') == '1\n'
    assert solve('1 1\na\n') == '0\n'
    assert solve('10 10\naaaaarpppp\nbbbbsssssu\ncciiiiiiqq\nddmmgggggg\neeebbbbbbb\nfffffqoooo\ngxxxxrrrrr\nhhfuuuuuuu\niiillqqqqq\njjjjjppwww\n') == '138\n'
    assert solve('10 10\naaaaaaaaaa\nbbbbbbbbbb\ncccccccccc\ndddddddddd\neeeeeeeeee\nffffffffff\ngggggggggg\nhhhhhhhhhh\niiiiiiiiii\njjjjjjjjjj\n') == '440\n'
    assert solve('10 10\nitttrrrnnn\nbbbbpppkdv\nbbbbpppkzv\nbbbbpppkzv\nbbbbpppbbv\nippeerrsss\nippeerrsss\nibbeeeesss\niiieeeeeef\nllorrrrvzz\n') == '14\n'
    assert solve('9 8\nwmmmmrww\nwmmmmrww\nwxxxxgww\nggggxgww\nssssmcww\nxxxxzcww\nwkwwwkww\nwcccccww\nwwwwwwww\n') == '45\n'
    print('OK')

if __name__ == '__main__':
    main()
