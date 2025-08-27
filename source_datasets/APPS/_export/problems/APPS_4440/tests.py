import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '1.000000000000\n'
    assert solve('999\n') == '36926037.000000000000\n'
    assert solve('430\n') == '2944703.703703703824\n'
    assert solve('1\n') == '0.037037037037\n'
    assert solve('1000\n') == '37037037.037037037313\n'
    assert solve('392\n') == '2230973.629629629664\n'
    print('OK')

if __name__ == '__main__':
    main()
