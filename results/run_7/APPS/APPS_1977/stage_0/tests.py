import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\nabcd\nbcde\nbcad\nbcde\n') == 'aaabcde\n'
    assert solve('5 3\nbwwwz\nhrhdh\nsepsp\nsqfaf\najbvw\n') == 'aaaepfafw\n'
    assert solve('7 6\nypnxnnp\npnxonpm\nnxanpou\nxnnpmud\nnhtdudu\nnpmuduh\npmutsnz\n') == 'aaaaaaadudsnz\n'
    assert solve('1 0\ng\n') == 'g\n'
    assert solve('1 1\ng\n') == 'a\n'
    assert solve('1 0\na\n') == 'a\n'
    assert solve('1 1\nz\n') == 'a\n'
    assert solve('4 16\ndfhs\nvgca\ndfgd\nvscd\n') == 'aaaaaaa\n'
    assert solve('1 0\nz\n') == 'z\n'
    print('OK')

if __name__ == '__main__':
    main()
