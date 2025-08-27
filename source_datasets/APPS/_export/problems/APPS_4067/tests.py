import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n121\n') == '021\n'
    assert solve('6\n000000\n') == '001122\n'
    assert solve('6\n211200\n') == '211200\n'
    assert solve('6\n120110\n') == '120120\n'
    assert solve('6\n111111\n') == '001122\n'
    assert solve('69\n000000000000000000000000000000000000000000000000000000000000000000000\n') == '000000000000000000000001111111111111111111111122222222222222222222222\n'
    assert solve('12\n222222200000\n') == '111222200001\n'
    assert solve('3\n111\n') == '012\n'
    assert solve('9\n222210000\n') == '122210001\n'
    assert solve('12\n111111111111\n') == '000011112222\n'
    assert solve('12\n222111220110\n') == '022011220110\n'
    assert solve('12\n000022220000\n') == '000022221111\n'
    assert solve('12\n012012222000\n') == '011012222001\n'
    assert solve('12\n222222111111\n') == '002222001111\n'
    assert solve('9\n211112221\n') == '000112221\n'
    assert solve('6\n220000\n') == '220011\n'
    assert solve('6\n002202\n') == '001212\n'
    assert solve('6\n222000\n') == '122001\n'
    assert solve('3\n002\n') == '012\n'
    assert solve('3\n000\n') == '012\n'
    print('OK')

if __name__ == '__main__':
    main()
