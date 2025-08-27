import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n7 5 3\n6 1 1\n6 6 1\n5 2 2\n') == 'abcabca\naaaaaa\naaaaaa\nababa\n'
    assert solve('1\n27 1 1\n') == 'aaaaaaaaaaaaaaaaaaaaaaaaaaa\n'
    assert solve('1\n30 26 25\n') == 'abcdefghijklmnopqrstuvwxyabcde\n'
    assert solve('1\n30 1 1\n') == 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n'
    assert solve('1\n200 1 1\n') == 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n'
    assert solve('1\n25 25 25\n') == 'abcdefghijklmnopqrstuvwxy\n'
    assert solve('1\n50 1 1\n') == 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n'
    assert solve('1\n51 1 1\n') == 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n'
    assert solve('1\n40 1 1\n') == 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n'
    assert solve('1\n100 3 2\n') == 'abababababababababababababababababababababababababababababababababababababababababababababababababab\n'
    assert solve('3\n72 26 25\n50 10 3\n60 1 1\n') == 'abcdefghijklmnopqrstuvwxyabcdefghijklmnopqrstuvwxyabcdefghijklmnopqrstuv\nabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcab\naaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n'
    print('OK')

if __name__ == '__main__':
    main()
