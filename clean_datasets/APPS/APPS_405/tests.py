import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n<<><\n') == '2\n'
    assert solve('5\n>>>>>\n') == '5\n'
    assert solve('4\n>><<\n') == '0\n'
    assert solve('3\n<<>\n') == '3\n'
    assert solve('3\n<<<\n') == '3\n'
    assert solve('3\n><<\n') == '0\n'
    assert solve('1\n<\n') == '1\n'
    assert solve('2\n<>\n') == '2\n'
    assert solve('3\n<>>\n') == '3\n'
    assert solve('3\n><>\n') == '1\n'
    assert solve('2\n><\n') == '0\n'
    assert solve('2\n>>\n') == '2\n'
    assert solve('2\n<<\n') == '2\n'
    assert solve('1\n>\n') == '1\n'
    assert solve('3\n>><\n') == '0\n'
    assert solve('3\n>>>\n') == '3\n'
    assert solve('3\n<><\n') == '1\n'
    assert solve('10\n<<<><<<>>>\n') == '6\n'
    assert solve('20\n><><<><<<>>>>>>>>>>>\n') == '11\n'
    assert solve('20\n<<<<<<<<<<><<<<>>>>>\n') == '15\n'
    print('OK')

if __name__ == '__main__':
    main()
