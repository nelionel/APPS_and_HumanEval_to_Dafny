import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('100210\n') == '001120\n'
    assert solve('11222121\n') == '11112222\n'
    assert solve('20\n') == '20\n'
    assert solve('1002\n') == '0012\n'
    assert solve('10\n') == '01\n'
    assert solve('000021\n') == '000012\n'
    assert solve('021\n') == '012\n'
    assert solve('2\n') == '2\n'
    assert solve('201\n') == '120\n'
    assert solve('2112120\n') == '1112220\n'
    assert solve('102\n') == '012\n'
    assert solve('202\n') == '202\n'
    assert solve('220201\n') == '122020\n'
    assert solve('12\n') == '12\n'
    assert solve('100022202\n') == '000122202\n'
    assert solve('01\n') == '01\n'
    assert solve('1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
