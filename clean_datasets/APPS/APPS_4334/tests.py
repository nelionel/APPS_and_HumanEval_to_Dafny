import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('red blue\n3 4\nred\n') == '2 4\n'
    assert solve('red blue\n5 5\nblue\n') == '5 4\n'
    assert solve('a b\n1 3\na\n') == '0 3\n'
    assert solve('aaa bbb\n10 10\nbbb\n') == '10 9\n'
    assert solve('abc arc\n3 6\nabc\n') == '2 6\n'
    assert solve('zzz xxx\n6 10\nxxx\n') == '6 9\n'
    assert solve('abcdeabcde opqrsopqrs\n7 2\nabcdeabcde\n') == '6 2\n'
    assert solve('length depth\n3 1\nlength\n') == '2 1\n'
    assert solve('rice bread\n3 6\nbread\n') == '3 5\n'
    assert solve('tea coffee\n4 4\ncoffee\n') == '4 3\n'
    assert solve('airport door\n5 5\nairport\n') == '4 5\n'
    print('OK')

if __name__ == '__main__':
    main()
