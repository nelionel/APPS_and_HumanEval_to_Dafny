import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\nabbba\n') == '1\n'
    assert solve('4\nabbab\n') == '0\n'
    assert solve('4\naaa\n') == '0\n'
    assert solve('4\naab\n') == '0\n'
    assert solve('4\naabaabbba\n') == '1\n'
    assert solve('6\naaaaaaaaaaaaaaaa\n') == '2\n'
    assert solve('7\nabbbaaabbbaaaab\n') == '2\n'
    assert solve('9\naaaabaaaaa\n') == '1\n'
    assert solve('4\na\n') == '0\n'
    assert solve('4\nb\n') == '0\n'
    assert solve('4\nab\n') == '0\n'
    assert solve('4\nbb\n') == '0\n'
    assert solve('4\naba\n') == '0\n'
    assert solve('4\nbbb\n') == '0\n'
    assert solve('4\nabab\n') == '0\n'
    assert solve('4\nabaa\n') == '0\n'
    assert solve('4\nabbbaaabba\n') == '1\n'
    assert solve('4\nababba\n') == '0\n'
    assert solve('4\naaaaaa\n') == '1\n'
    assert solve('5\nbbbbaabaaa\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
