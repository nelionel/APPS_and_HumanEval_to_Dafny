import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n6 4 5 5\n') == '1'
    assert solve('3\n0 1 2\n') == '0'
    assert solve('4\n821 500 479 717\n') == '239'
    assert solve('2\n1000000000 1000000000\n') == '1000000000'
    assert solve('2\n0 0\n') == '0'
    assert solve('3\n1000000000 1000000000 1000000000\n') == '500000000'
    assert solve('2\n296202684 210139426\n') == '210139426'
    assert solve('3\n425950796 368258337 278906507\n') == '139453253'
    print('OK')

if __name__ == '__main__':
    main()
