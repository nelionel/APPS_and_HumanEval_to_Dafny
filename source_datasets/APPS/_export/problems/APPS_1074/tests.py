import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('129\n') == '1\n'
    assert solve('0\n') == '0\n'
    assert solve('4\n') == '0\n'
    assert solve('6\n') == '0\n'
    assert solve('16\n') == '0\n'
    assert solve('299593\n') == '7\n'
    assert solve('398929\n') == '4\n'
    assert solve('860076\n') == '1\n'
    assert solve('262144\n') == '1\n'
    assert solve('1000000\n') == '2\n'
    assert solve('266305\n') == '4\n'
    assert solve('456910\n') == '2\n'
    assert solve('953086\n') == '0\n'
    assert solve('23982\n') == '0\n'
    assert solve('9852\n') == '1\n'
    assert solve('569\n') == '2\n'
    assert solve('11249\n') == '1\n'
    assert solve('73\n') == '3\n'
    assert solve('2122\n') == '2\n'
    assert solve('6218\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
