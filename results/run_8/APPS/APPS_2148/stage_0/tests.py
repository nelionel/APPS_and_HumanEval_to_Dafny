import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 2\n5 5 6 8 3 12\n') == '2 6.0 9.87298334621 13.3370849613 12.5187346573 13.3370849613\n'
    assert solve('1 1\n5\n') == '1\n'
    assert solve('5 300\n939 465 129 611 532\n') == '300 667.864105343 1164.9596696 1522.27745533 2117.05388391\n'
    assert solve('5 1\n416 387 336 116 81\n') == '1 1 1 1 1\n'
    assert solve('3 10\n1 100 1000\n') == '10 10 10\n'
    assert solve('2 1\n2 20\n') == '1 1\n'
    assert solve('3 2\n10 10 100\n') == '2 6.0 2\n'
    print('OK')

if __name__ == '__main__':
    main()
