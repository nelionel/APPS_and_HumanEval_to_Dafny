import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 0\n') == '16\noooo'
    assert solve('0 4\n') == '-16\nxxxx'
    assert solve('8 6\n') == '46\nxxxooooooooxxx'
    assert solve('1 1\n') == '0\nox'
    assert solve('38 5\n') == '1431\nxxxooooooooooooooooooooooooooooooooooooooxx'
    assert solve('2 122\n') == '-4960\nxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxoxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxoxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'
    assert solve('4 2\n') == '14\nxoooox'
    assert solve('4 9\n') == '-13\nxxoxxoxxoxxox'
    assert solve('8 10\n') == '16\nxxxxoooooooxxxoxxx'
    assert solve('206 209\n') == '34847\nxxxxxxxxxxxxxxxxxxxoooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooxxxxxxxxxxxxxxxxxxxoxxxxxxxxxxxxxxxxxxxoxxxxxxxxxxxxxxxxxxxoxxxxxxxxxxxxxxxxxxxoxxxxxxxxxxxxxxxxxxxoxxxxxxxxxxxxxxxxxxxoxxxxxxxxxxxxxxxxxxxoxxxxxxxxxxxxxxxxxxxoxxxxxxxxxxxxxxxxxxxoxxxxxxxxxxxxxxxxxxx'
    assert solve('5 17\n') == '-44\nxxxoxxxoxxxoxxxoxxxoxx'
    assert solve('1 2\n') == '-1\nxox'
    assert solve('2 1\n') == '3\noox'
    assert solve('1 1\n') == '0\nox'
    assert solve('1 0\n') == '1\no'
    assert solve('0 1\n') == '-1\nx'
    assert solve('2 2\n') == '2\nxoox'
    assert solve('4 1\n') == '15\noooox'
    assert solve('4 2\n') == '14\nxoooox'
    assert solve('4 3\n') == '11\nxxoooox'
    print('OK')

if __name__ == '__main__':
    main()
