import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\nKrishna 67 68 69\nArjun 70 98 63\nMalika 52 56 60\nMalika') == '56.00'
    assert solve('2\nHarsh 25 26.5 28\nAnurag 26 28 30\nHarsh') == '26.50'
    print('OK')

if __name__ == '__main__':
    main()
