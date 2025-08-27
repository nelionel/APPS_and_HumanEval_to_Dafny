import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n123456\n') == '124124\n'
    assert solve('3\n12345\n') == '100100\n'
    assert solve('3\n776554554\n') == '776776776\n'
    assert solve('3\n145023023\n') == '145145145\n'
    assert solve('3\n3021001003\n') == '100100100100\n'
    assert solve('10\n6277\n') == '1000000000\n'
    assert solve('10\n9969441321\n') == '9969441322\n'
    assert solve('3\n352474474\n') == '353353353\n'
    assert solve('3\n220330330\n') == '221221221\n'
    assert solve('3\n29939939929\n') == '100100100100\n'
    assert solve('4\n50265026\n') == '50275027\n'
    assert solve('2\n7474747474\n') == '7575757575\n'
    assert solve('3\n999999999\n') == '100100100100\n'
    assert solve('4\n999999999\n') == '100010001000\n'
    assert solve('1\n6789\n') == '7777\n'
    print('OK')

if __name__ == '__main__':
    main()
