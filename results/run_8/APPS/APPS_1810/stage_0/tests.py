import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3000\n') == '1'
    assert solve('2520\n') == '1'
    assert solve('2519\n') == '0'
    assert solve('2521\n') == '1'
    assert solve('1\n') == '0'
    assert solve('314159265\n') == '124666'
    assert solve('718281828459045235\n') == '285032471610732'
    assert solve('1000000000000000000\n') == '396825396825396'
    assert solve('987654321234567890\n') == '391926317950225'
    assert solve('3628800\n') == '1440'
    assert solve('504000000000000000\n') == '200000000000000'
    print('OK')

if __name__ == '__main__':
    main()
