import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\ni\nlove\nyou\n<3i<3love<23you<3\n') == 'yes\n'
    assert solve('7\ni\nam\nnot\nmain\nin\nthe\nfamily\n<3i<>3am<3the<3<main<3in<3the<3><3family<3\n') == 'no\n'
    assert solve('3\ni\nlove\nyou\n<3i<3lo<3ve<3y<<<<<<<ou3<3\n') == 'yes\n'
    assert solve('4\na\nb\nc\nd\n<3a<3b<3c<3d\n') == 'no\n'
    assert solve('4\na\nb\nc\nd\na<3b<3c<3d<3\n') == 'no\n'
    assert solve('3\ni\nlove\nyou\n<3i<3love<3you<3\n') == 'yes\n'
    assert solve('1\na\na\n') == 'no\n'
    assert solve('1\na\n<3a<3b\n') == 'yes\n'
    assert solve('1\naa\n<3a<3\n') == 'no\n'
    assert solve('3\ni\nlove\nyou\n<3i<3love<23you<3ww\n') == 'yes\n'
    assert solve('3\ni\nlove\nyou\n<3ilove<23you<3\n') == 'no\n'
    assert solve('2\na\ni\n<3ai<3\n') == 'no\n'
    print('OK')

if __name__ == '__main__':
    main()
