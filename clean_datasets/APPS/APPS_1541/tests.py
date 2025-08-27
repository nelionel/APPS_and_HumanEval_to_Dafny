import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('=^==\n') == 'balance\n'
    assert solve('9===^==1\n') == 'left\n'
    assert solve('2==^7==\n') == 'right\n'
    assert solve('41^52==\n') == 'balance\n'
    assert solve('=^2=4=1===1=\n') == 'right\n'
    assert solve('9=6===5==3=9=1=1^7=1==\n') == 'left\n'
    assert solve('85=61=36=^93===4==44==35==94===39===15===\n') == 'right\n'
    assert solve('==88=^95==83=45===8====73===7==7====1=29====29=8=85=\n') == 'right\n'
    assert solve('==41^52==\n') == 'balance\n'
    assert solve('2===================^2\n') == 'left\n'
    assert solve('9^=============1\n') == 'right\n'
    assert solve('4=========^=55\n') == 'left\n'
    assert solve('123^321\n') == 'balance\n'
    assert solve('7^1=2\n') == 'balance\n'
    assert solve('589==^==958\n') == 'right\n'
    print('OK')

if __name__ == '__main__':
    main()
