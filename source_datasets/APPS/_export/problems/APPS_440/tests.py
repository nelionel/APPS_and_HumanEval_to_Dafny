import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\nweird\n') == 'werd\n'
    assert solve('4\nword\n') == 'word\n'
    assert solve('5\naaeaa\n') == 'a\n'
    assert solve('100\naaaaabbbbboyoyoyoyoyacadabbbbbiuiufgiuiuaahjabbbklboyoyoyoyoyaaaaabbbbbiuiuiuiuiuaaaaabbbbbeyiyuyzyw\n') == 'abbbbbocadabbbbbifgihjabbbklbobbbbbibbbbbezyw\n'
    assert solve('69\nbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb\n') == 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb\n'
    assert solve('12\nmmmmmmmmmmmm\n') == 'mmmmmmmmmmmm\n'
    assert solve('18\nyaywptqwuyiqypwoyw\n') == 'ywptqwuqypwow\n'
    assert solve('85\nbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb\n') == 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb\n'
    assert solve('13\nmmmmmmmmmmmmm\n') == 'mmmmmmmmmmmmm\n'
    assert solve('10\nmmmmmmmmmm\n') == 'mmmmmmmmmm\n'
    assert solve('11\nmmmmmmmmmmm\n') == 'mmmmmmmmmmm\n'
    assert solve('15\nmmmmmmmmmmmmmmm\n') == 'mmmmmmmmmmmmmmm\n'
    assert solve('1\na\n') == 'a\n'
    assert solve('14\nmmmmmmmmmmmmmm\n') == 'mmmmmmmmmmmmmm\n'
    assert solve('33\nmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmm\n') == 'mmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmm\n'
    assert solve('79\nbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb\n') == 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb\n'
    assert solve('90\nbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb\n') == 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb\n'
    assert solve('2\naa\n') == 'a\n'
    assert solve('18\niuiuqpyyaoaetiwliu\n') == 'iqpytiwli\n'
    assert solve('5\nxxxxx\n') == 'xxxxx\n'
    print('OK')

if __name__ == '__main__':
    main()
