import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\nabbaac\nac\nbccddaaf\nzzzzzzzzzz\n') == 'abac\nac\nbcdaf\nzzzzzz\n'
    assert solve('1\nassaad\n') == 'asad\n'
    assert solve('6\nabbaac\nabbaac\nabbaac\nac\nbccddaaf\nzzzzzzzzzz\n') == 'abac\nabac\nabac\nac\nbcdaf\nzzzzzz\n'
    assert solve('1\nsaallaammddookkhhj\n') == 'salamdokhj\n'
    assert solve('11\nabbaac\nabbaac\nabbaac\nabbaac\nabbaac\nabbaac\nabbaac\nabbaac\nac\nbccddaaf\nzzzzzzzzzz\n') == 'abac\nabac\nabac\nabac\nabac\nabac\nabac\nabac\nac\nbcdaf\nzzzzzz\n'
    assert solve('10\nabbaac\nac\nbccddaaf\nzzzzzzzzzz\nabbaac\nac\nbccddaaf\nzzzzzzzzzz\nbccddaaf\nzzzzzzzzzz\n') == 'abac\nac\nbcdaf\nzzzzzz\nabac\nac\nbcdaf\nzzzzzz\nbcdaf\nzzzzzz\n'
    assert solve('2\nabbaac\nac\n') == 'abac\nac\n'
    assert solve('13\naaaa\naaaa\naaaa\naaaa\naaaa\naaaa\naaaa\naaaa\naaaa\naaaa\naaaa\naaaa\naaaa\n') == 'aaa\naaa\naaa\naaa\naaa\naaa\naaa\naaa\naaa\naaa\naaa\naaa\naaa\n'
    print('OK')

if __name__ == '__main__':
    main()
