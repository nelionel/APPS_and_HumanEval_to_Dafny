import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 0\n') == '4\n'
    assert solve('2 1\n') == '7\n'
    assert solve('3 2\n') == '21\n'
    assert solve('1 411\n') == '485514976\n'
    assert solve('1 692\n') == '860080936\n'
    assert solve('16 8\n') == '7937\n'
    assert solve('18 12\n') == '143361\n'
    assert solve('1 1000000000000000000\n') == '719476261\n'
    assert solve('0 24\n') == '0\n'
    assert solve('24 0\n') == '48\n'
    assert solve('1000000000000000000 1\n') == '195\n'
    assert solve('348612312017571993 87570063840727716\n') == '551271547\n'
    assert solve('314647997243943415 107188213956410843\n') == '109575135\n'
    assert solve('375000003 2\n') == '0\n'
    assert solve('451 938\n') == '598946958\n'
    assert solve('4 1669\n') == '185365669\n'
    assert solve('24 347\n') == '860029201\n'
    assert solve('1619 1813\n') == '481568710\n'
    assert solve('280 472\n') == '632090765\n'
    assert solve('1271 237\n') == '27878991\n'
    print('OK')

if __name__ == '__main__':
    main()
