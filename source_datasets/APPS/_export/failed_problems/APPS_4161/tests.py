import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '9\n'
    assert solve('200\n') == '10813692\n'
    assert solve('1\n') == '1\n'
    assert solve('199\n') == '10611772\n'
    assert solve('198\n') == '10493367\n'
    assert solve('197\n') == '10290813\n'
    assert solve('196\n') == '10174780\n'
    assert solve('195\n') == '9997134\n'
    assert solve('53\n') == '194157\n'
    assert solve('157\n') == '5205481\n'
    assert solve('120\n') == '2332104\n'
    assert solve('161\n') == '5610705\n'
    assert solve('98\n') == '1255101\n'
    assert solve('3\n') == '30\n'
    assert solve('4\n') == '76\n'
    assert solve('5\n') == '141\n'
    assert solve('6\n') == '267\n'
    assert solve('7\n') == '400\n'
    print('OK')

if __name__ == '__main__':
    main()
