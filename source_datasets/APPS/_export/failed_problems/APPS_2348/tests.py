import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('A278832\n') == ''
    assert solve('A089956\n') == ''
    assert solve('A089957\n') == ''
    assert solve('A144045\n') == ''
    print('OK')

if __name__ == '__main__':
    main()
