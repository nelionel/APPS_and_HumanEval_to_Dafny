import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '3\n'
    assert solve('4\n') == '7\n'
    assert solve('1000000000000\n') == '1099511627775\n'
    assert solve('999999999999\n') == '1099511627775\n'
    assert solve('549755813888\n') == '1099511627775\n'
    assert solve('549755813887\n') == '549755813887\n'
    assert solve('1\n') == '1\n'
    assert solve('522\n') == '1023\n'
    assert solve('4575\n') == '8191\n'
    assert solve('6426\n') == '8191\n'
    assert solve('9445\n') == '16383\n'
    assert solve('8772\n') == '16383\n'
    assert solve('453002\n') == '524287\n'
    assert solve('551553\n') == '1048575\n'
    assert solve('741659\n') == '1048575\n'
    assert solve('687813\n') == '1048575\n'
    assert solve('810572\n') == '1048575\n'
    assert solve('707813884927\n') == '1099511627775\n'
    assert solve('210678746271\n') == '274877906943\n'
    assert solve('913056879650\n') == '1099511627775\n'
    print('OK')

if __name__ == '__main__':
    main()
