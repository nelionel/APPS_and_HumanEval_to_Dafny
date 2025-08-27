import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\ngood\n') == '0\ngood\n'
    assert solve('4\naabc\n') == '2\nab\n'
    assert solve('3\naaa\n') == '3\n\n'
    assert solve('1\na\n') == '1\n\n'
    assert solve('2\naa\n') == '2\n\n'
    assert solve('4\nabbb\n') == '2\nab\n'
    assert solve('33\njffufkhhlvdkeagezgwsoikbyqxzqwkvc\n') == '1\njffufkhlvdkeagezgwsoikbyqxzqwkvc\n'
    assert solve('100\nabbbbaabbbbababbbabababbbabaabaababaaababbbaaaabbabbbbbbbabbbbbbbbabbbaaababbaaabbabbaabaaabaaabbabb\n') == '38\nabbaabbababababababaabababababbaabbabababaababbaabbabaabababba\n'
    assert solve('5\nbdbbc\n') == '1\nbdbc\n'
    assert solve('3\nwqq\n') == '1\nwq\n'
    assert solve('1\nf\n') == '1\n\n'
    assert solve('3\naab\n') == '1\nab\n'
    assert solve('7\nabccdda\n') == '1\nabcdda\n'
    assert solve('5\naaaad\n') == '3\nad\n'
    print('OK')

if __name__ == '__main__':
    main()
