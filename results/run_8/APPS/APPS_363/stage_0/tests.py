import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('13\n') == '17\n'
    assert solve('4\n') == '4\n'
    assert solve('100\n') == '192\n'
    assert solve('99\n') == '189\n'
    assert solve('1000000000\n') == '8888888899\n'
    assert solve('1000000\n') == '5888896\n'
    assert solve('999\n') == '2889\n'
    assert solve('55\n') == '101\n'
    assert solve('222222222\n') == '1888888896\n'
    assert solve('8\n') == '8\n'
    assert solve('13\n') == '17\n'
    assert solve('313\n') == '831\n'
    assert solve('1342\n') == '4261\n'
    assert solve('30140\n') == '139594\n'
    assert solve('290092\n') == '1629447\n'
    assert solve('2156660\n') == '13985516\n'
    assert solve('96482216\n') == '760746625\n'
    assert solve('943006819\n') == '8375950269\n'
    assert solve('1\n') == '1\n'
    assert solve('7\n') == '7\n'
    print('OK')

if __name__ == '__main__':
    main()
