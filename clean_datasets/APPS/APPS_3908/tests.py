import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('aaabb\n') == '6\n'
    assert solve('usaco\n') == '1\n'
    assert solve('lol\n') == '2\n'
    assert solve('qdpinbmcrfwxpdbfgozvvocemjructoadewegtvbvbfwwrpgyeaxgddrwvlqnygwmwhmrhaizpyxvgaflrsvzhhzrouvpxrkxfza\n') == '37\n'
    assert solve('cc\n') == '2\n'
    assert solve('qqq\n') == '3\n'
    assert solve('aaaa\n') == '6\n'
    assert solve('bdhzijklmaopxqrstnfugvcwye\n') == '1\n'
    assert solve('bdhzijklmaopxqrstnfugvcwyeb\n') == '2\n'
    assert solve('zy\n') == '1\n'
    assert solve('zzzzzzzzzzzzzzzz\n') == '120\n'
    assert solve('aaaaaaaaaaa\n') == '55\n'
    assert solve('abccabaccddbabddab\n') == '16\n'
    assert solve('abcdefghijklyyyyyyymnopqrstuvwxabcdefghijklyyyyyyymnopqrstuvwxabcdefghijklyyyyyyymnopqrstuvwxabcdefghijklyyyyyyymnopqrstuvwxabcdefghijklyyyyyyymnopqrstuvwxabcdefghijklzzzzzzzmnopqrstuvwxabcdefghijklzzzzzzzmnopqrstuvwxabcdefghijklzzzzzzzmnopqrstuvwxabcdefghijklzzzzzzzmnopqrstuvwxabcdefghijklzzzzzzzmnopqrstuvwx\n') == '1225\n'
    assert solve('abcdefghijklmnopqrstuvwxabcdefghijklmnopqrstuvwxabcdefghijklmnopqrstuvwxabcdefghijklmnopqrstuvwxabcdefghijklmnopqrstuvwxabcdefghijklmnopqrstuvwxyyyyyyyyyzzzzzzzzzabcdefghijklmnopqrstuvwxabcdefghijklmnopqrstuvwxabcdefghijklmnopqrstuvwxabcdefghijklmnopqrstuvwx\n') == '81\n'
    assert solve('abcdefghijklamnopqrstuvwxyza\n') == '3\n'
    assert solve('abcdefghijklmnopqrstuvwxyz\n') == '1\n'
    assert solve('zyxwvutsrqponmlkjihgfedcba\n') == '1\n'
    assert solve('abcdefghijklmnopqrstuvwxyzzyxwvutsrqponmlkjihgfedcba\n') == '2\n'
    assert solve('llllloooolllll\n') == '45\n'
    print('OK')

if __name__ == '__main__':
    main()
