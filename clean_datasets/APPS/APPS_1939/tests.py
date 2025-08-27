import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 4\n') == '4 0 \n0 4 \n'
    assert solve('4 7\n') == '7 0 0 0 \n0 7 0 0 \n0 0 7 0 \n0 0 0 7 \n'
    assert solve('1 8\n') == '8 \n'
    assert solve('9 3\n') == '3 0 0 0 0 0 0 0 0 \n0 3 0 0 0 0 0 0 0 \n0 0 3 0 0 0 0 0 0 \n0 0 0 3 0 0 0 0 0 \n0 0 0 0 3 0 0 0 0 \n0 0 0 0 0 3 0 0 0 \n0 0 0 0 0 0 3 0 0 \n0 0 0 0 0 0 0 3 0 \n0 0 0 0 0 0 0 0 3 \n'
    assert solve('1 407\n') == '407 \n'
    assert solve('11 547\n') == '547 0 0 0 0 0 0 0 0 0 0 \n0 547 0 0 0 0 0 0 0 0 0 \n0 0 547 0 0 0 0 0 0 0 0 \n0 0 0 547 0 0 0 0 0 0 0 \n0 0 0 0 547 0 0 0 0 0 0 \n0 0 0 0 0 547 0 0 0 0 0 \n0 0 0 0 0 0 547 0 0 0 0 \n0 0 0 0 0 0 0 547 0 0 0 \n0 0 0 0 0 0 0 0 547 0 0 \n0 0 0 0 0 0 0 0 0 547 0 \n0 0 0 0 0 0 0 0 0 0 547 \n'
    assert solve('2 7\n') == '7 0 \n0 7 \n'
    assert solve('4 3\n') == '3 0 0 0 \n0 3 0 0 \n0 0 3 0 \n0 0 0 3 \n'
    assert solve('3 2\n') == '2 0 0 \n0 2 0 \n0 0 2 \n'
    print('OK')

if __name__ == '__main__':
    main()
