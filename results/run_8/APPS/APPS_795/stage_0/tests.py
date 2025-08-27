import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n') == '1\n'
    assert solve('74\n') == '35\n'
    assert solve('1000\n') == '881\n'
    assert solve('586\n') == '472\n'
    assert solve('2\n') == '0\n'
    assert solve('362\n') == '258\n'
    assert solve('778\n') == '653\n'
    assert solve('194\n') == '120\n'
    assert solve('906\n') == '786\n'
    assert solve('659\n') == '535\n'
    assert solve('75\n') == '37\n'
    assert solve('787\n') == '664\n'
    assert solve('851\n') == '730\n'
    assert solve('563\n') == '446\n'
    assert solve('979\n') == '862\n'
    assert solve('395\n') == '291\n'
    assert solve('755\n') == '634\n'
    assert solve('171\n') == '103\n'
    assert solve('883\n') == '759\n'
    assert solve('400\n') == '294\n'
    print('OK')

if __name__ == '__main__':
    main()
