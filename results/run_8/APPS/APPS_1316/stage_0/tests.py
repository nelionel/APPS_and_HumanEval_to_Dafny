import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8 2\naaacaabb\n') == '2\n'
    assert solve('2 1\nab\n') == '1\n'
    assert solve('4 2\nabab\n') == '0\n'
    assert solve('53 3\naaabbbaabbbzzzzzzzzzzzzzzzzxxxxxxxxxxxxxxxxxxxxxxxxxx\n') == '8\n'
    assert solve('1 1\nq\n') == '1\n'
    assert solve('92 5\nwwwwwwwwwwwwwwwwwgggggggggggggggbbbbyyyyyyyyyyyyyyjjjjjjjjjjjuuuuuuuuaaaaaaaaaaaafooooooooig\n') == '3\n'
    assert solve('13 3\nzzzzzzzzzoosd\n') == '3\n'
    assert solve('38 2\nsssssssssssgggggggggzzsssaagttttttkdys\n') == '6\n'
    assert solve('83 2\njjjjjjjjjjjjjjjjjmmmmmmmmwwwwwwwwwwwcccccjjjjjjjppppppppppppccccccccqqqqqqqqqqktjkn\n') == '11\n'
    assert solve('3 1\nzzz\n') == '3\n'
    assert solve('3 1\naab\n') == '2\n'
    assert solve('5 1\naaabb\n') == '3\n'
    assert solve('6 2\nzzzzzz\n') == '3\n'
    assert solve('5 1\naaaab\n') == '4\n'
    assert solve('4 1\naaaa\n') == '4\n'
    assert solve('13 2\nabbacadaeafag\n') == '1\n'
    assert solve('5 1\nzzzzz\n') == '5\n'
    assert solve('5 1\naaaaa\n') == '5\n'
    assert solve('4 4\nzzzz\n') == '1\n'
    assert solve('3 2\nzzz\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
