import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n') == '6\n'
    assert solve('5 15\n') == '1\n'
    assert solve('2500 3750\n') == '4691251\n'
    assert solve('1050 0\n') == '1\n'
    assert solve('2500 7500\n') == '1\n'
    assert solve('1198 3594\n') == '1\n'
    assert solve('148 35\n') == '666\n'
    assert solve('602 293\n') == '43365\n'
    assert solve('2048 2806\n') == '3078045\n'
    assert solve('446 491\n') == '118173\n'
    print('OK')

if __name__ == '__main__':
    main()
