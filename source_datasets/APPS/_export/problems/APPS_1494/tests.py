import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('aaaaa\naa\n') == '2 2 1 1 0 0\n'
    assert solve('axbaxxb\nab\n') == '0 1 1 2 1 1 0 0\n'
    assert solve('aabb\nab\n') == '1 1 1 0 0\n'
    assert solve('aaaaaaaaaaaaaaa\na\n') == '15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 0\n'
    assert solve('aaaaaaaaaaa\nb\n') == '0 0 0 0 0 0 0 0 0 0 0 0\n'
    assert solve('ababababababababa\naba\n') == '4 4 4 4 4 4 3 3 3 2 2 2 1 1 1 0 0 0\n'
    assert solve('axxbaxxbaxxb\nab\n') == '0 0 1 1 2 2 3 2 2 1 1 0 0\n'
    assert solve('axaxxbaxabxbaxxbxb\nab\n') == '1 1 2 2 3 3 3 3 3 3 3 3 3 2 2 1 1 0 0\n'
    assert solve('ababcc\nabc\n') == '1 1 1 1 0 0 0\n'
    assert solve('a\na\n') == '1 0\n'
    assert solve('a\nb\n') == '0 0\n'
    assert solve('a\naa\n') == '0 0\n'
    assert solve('a\nab\n') == '0 0\n'
    assert solve('a\nbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb\n') == '0 0\n'
    assert solve('a\naaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == '0 0\n'
    assert solve('abxxxaxbxaxxxba\naba\n') == '0 0 1 1 1 1 2 2 2 2 1 1 1 0 0 0\n'
    print('OK')

if __name__ == '__main__':
    main()
