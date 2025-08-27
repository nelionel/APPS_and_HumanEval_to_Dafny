import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n') == '3'
    assert solve('2\n') == '2'
    assert solve('1\n') == '1'
    assert solve('1000000000\n') == '30'
    assert solve('96145460\n') == '27'
    assert solve('47814355\n') == '26'
    assert solve('33554430\n') == '25'
    assert solve('33554431\n') == '25'
    assert solve('33554432\n') == '26'
    assert solve('33554434\n') == '26'
    assert solve('946942894\n') == '30'
    assert solve('40052789\n') == '26'
    assert solve('781222222\n') == '30'
    assert solve('723061816\n') == '30'
    assert solve('108461089\n') == '27'
    assert solve('517188853\n') == '29'
    assert solve('237913214\n') == '28'
    assert solve('952679912\n') == '30'
    assert solve('458841431\n') == '29'
    assert solve('654645765\n') == '30'
    print('OK')

if __name__ == '__main__':
    main()
