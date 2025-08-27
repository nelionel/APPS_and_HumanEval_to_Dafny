import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('Sunny\n') == 'Cloudy\n'
    assert solve('Rainy\n') == 'Sunny\n'
    assert solve('Cloudy\n') == 'Rainy\n'
    print('OK')

if __name__ == '__main__':
    main()
