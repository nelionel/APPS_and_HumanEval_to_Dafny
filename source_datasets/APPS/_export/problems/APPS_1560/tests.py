import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\nrbbrr\n') == '1\n'
    assert solve('5\nbbbbb\n') == '2\n'
    assert solve('3\nrbr\n') == '0\n'
    assert solve('13\nrbbbrbrrbrrbb\n') == '3\n'
    assert solve('18\nrrrrrrrrrrrrrrrrrb\n') == '8\n'
    assert solve('100\nbrbbbrrrbbrbrbbrbbrbbbbrbbrrbbbrrbbbbrbrbbbbbbbbbbbbbbbbrrrrbbbbrrrbbbbbbbrbrrbrbbbbrrrbbbbrbbrbbbrb\n') == '34\n'
    assert solve('166\nrbbbbbbbbbbbbrbrrbbrbbbrbbbbbbbbbbrbbbbbbrbbbrbbbbbrbbbbbbbrbbbbbbbrbbrbbbbbbbbrbbbbbbbbbbbbbbrrbbbrbbbbbbbbbbbbbbrbrbbbbbbbbbbbrbbbbbbbbbbbbbbrbbbbbbbbbbbbbbbbbbbbbb\n') == '70\n'
    assert solve('1\nr\n') == '0\n'
    assert solve('1\nb\n') == '0\n'
    assert solve('2\nrb\n') == '0\n'
    assert solve('2\nbr\n') == '0\n'
    assert solve('2\nrr\n') == '1\n'
    assert solve('2\nbb\n') == '1\n'
    assert solve('8\nrbbrbrbr\n') == '1\n'
    assert solve('7\nrrbrbrb\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
