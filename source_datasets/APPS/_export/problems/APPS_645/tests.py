import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('ee\n') == '2\n'
    assert solve('z\n') == '0\n'
    assert solve('0ay1\n') == '2\n'
    assert solve('0abcdefghijklmnopqrstuvwxyz1234567896\n') == '10\n'
    assert solve('0a0a9e9e2i2i9o9o6u6u9z9z4x4x9b9b\n') == '18\n'
    assert solve('01234567890123456789012345678901234567890123456789\n') == '25\n'
    assert solve('qwertyuioplkjhgfdsazxcvbnmqwertyuioplkjhgfdsazxcvb\n') == '10\n'
    assert solve('cjw2dwmr10pku4yxohe0wglktd\n') == '4\n'
    assert solve('6z2tx805jie8cfybwtfqvmlveec3iak5z5u3lu62vbxyqht6\n') == '13\n'
    assert solve('kaq7jyialrfp4ilkni90eq8v3amcbygon7py0hb8z26fbl8ss1\n') == '13\n'
    assert solve('hpwn50zgbmct80k9rizjqg40nycgs0acwikjqt11nr6m61krfs\n') == '8\n'
    assert solve('l3rw91a4m25l8iytxyeuixsegzcbm4h41ornf3pixkrmwznrzc\n') == '14\n'
    assert solve('2222\n') == '0\n'
    assert solve('13579\n') == '5\n'
    assert solve('1\n') == '1\n'
    assert solve('0\n') == '0\n'
    assert solve('a\n') == '1\n'
    assert solve('y\n') == '0\n'
    assert solve('w\n') == '0\n'
    assert solve('oo\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
