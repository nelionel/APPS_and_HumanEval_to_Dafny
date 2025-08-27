import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['1', 'abgcd dchbag']) == ['8']
    assert solve(['4', 'aaa aaa', 'zaaax yaaaw', 'zax yaw', 'zx yw']) == ['6', '6', '2', '0']
    print('OK')

if __name__ == '__main__':
    main()
