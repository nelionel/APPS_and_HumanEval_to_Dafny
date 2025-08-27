import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('20 12 6\n') == '12\n'
    assert solve('1000 1 1000\n') == '1000000\n'
    assert solve('999 10 1000\n') == '100000\n'
    assert solve('522 575 426\n') == '426\n'
    assert solve('445 772 81\n') == '81\n'
    assert solve('447 629 497\n') == '497\n'
    assert solve('2 5 325\n') == '325\n'
    assert solve('82 4 417\n') == '8757\n'
    assert solve('56 2 902\n') == '25256\n'
    assert solve('346 346 537\n') == '537\n'
    assert solve('819 925 918\n') == '918\n'
    print('OK')

if __name__ == '__main__':
    main()
