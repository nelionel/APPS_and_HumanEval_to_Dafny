import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '3\n'
    assert solve('3\n') == '7\n'
    assert solve('4\n') == '14\n'
    assert solve('1\n') == '1\n'
    assert solve('10\n') == '175\n'
    assert solve('2000\n') == '1333335000\n'
    assert solve('1747\n') == '888644743\n'
    assert solve('889\n') == '117099969\n'
    assert solve('1999\n') == '1331335999\n'
    assert solve('914\n') == '127259419\n'
    assert solve('996\n') == '164675486\n'
    assert solve('17\n') == '833\n'
    assert solve('50\n') == '20875\n'
    assert solve('91\n') == '125671\n'
    assert solve('92\n') == '129858\n'
    assert solve('256\n') == '2796416\n'
    assert solve('512\n') == '22370048\n'
    assert solve('666\n') == '49235271\n'
    assert solve('667\n') == '49457383\n'
    assert solve('314\n') == '5160119\n'
    print('OK')

if __name__ == '__main__':
    main()
