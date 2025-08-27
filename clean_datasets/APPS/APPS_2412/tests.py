import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n13\n7818005553535\n11\n31415926535\n') == 'YES\nNO\n'
    assert solve('1\n11\n80000000000\n') == 'YES\n'
    assert solve('1\n11\n83583640644\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
