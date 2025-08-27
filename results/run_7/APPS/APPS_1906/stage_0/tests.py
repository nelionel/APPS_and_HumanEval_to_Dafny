import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('12\n') == '2'
    assert solve('2519\n') == '576'
    assert solve('2521\n') == '577'
    assert solve('1\n') == '1'
    assert solve('314159265\n') == '71807832'
    assert solve('718281828459045235\n') == '164178703647781768'
    assert solve('1000000000000000000\n') == '228571428571428571'
    assert solve('987654321234567890\n') == '225749559139329804'
    assert solve('3628800\n') == '829440'
    assert solve('504000000000000000\n') == '115200000000000000'
    print('OK')

if __name__ == '__main__':
    main()
