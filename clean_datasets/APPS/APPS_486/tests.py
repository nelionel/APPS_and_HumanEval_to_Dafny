import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('390\n') == '216\n'
    assert solve('7\n') == '7\n'
    assert solve('1000000000\n') == '387420489\n'
    assert solve('1\n') == '1\n'
    assert solve('9\n') == '9\n'
    assert solve('2000000000\n') == '387420489\n'
    assert solve('4876\n') == '2268\n'
    assert solve('889878787\n') == '301327047\n'
    assert solve('1382011913\n') == '387420489\n'
    assert solve('999999999\n') == '387420489\n'
    assert solve('396579088\n') == '114791256\n'
    assert solve('890133136\n') == '306110016\n'
    assert solve('485908655\n') == '133923132\n'
    assert solve('261560170\n') == '47829690\n'
    assert solve('391789744\n') == '114791256\n'
    assert solve('480330141\n') == '133923132\n'
    assert solve('691993260\n') == '229582512\n'
    assert solve('483212601\n') == '133923132\n'
    assert solve('892295273\n') == '306110016\n'
    assert solve('389041744\n') == '102036672\n'
    print('OK')

if __name__ == '__main__':
    main()
