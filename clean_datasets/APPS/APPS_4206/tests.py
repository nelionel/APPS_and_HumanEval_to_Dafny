import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3121\n') == '2\n'
    assert solve('6\n') == '1\n'
    assert solve('1000000000000000000000000000000000\n') == '33\n'
    assert solve('201920181\n') == '4\n'
    assert solve('4\n') == '0\n'
    assert solve('10\n') == '1\n'
    assert solve('11\n') == '0\n'
    assert solve('12\n') == '1\n'
    assert solve('13\n') == '1\n'
    assert solve('31\n') == '1\n'
    assert solve('14139582796\n') == '6\n'
    assert solve('1670000\n') == '5\n'
    assert solve('604500\n') == '5\n'
    assert solve('40041\n') == '2\n'
    assert solve('10000170\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
