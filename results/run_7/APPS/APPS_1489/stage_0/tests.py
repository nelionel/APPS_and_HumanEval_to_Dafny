import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 1\n1 2\n2 1\n2 2\n') == '16\n'
    assert solve('2\n-1 -1\n0 1\n') == '9\n'
    assert solve('1\n0 0\n') == '3\n'
    assert solve('9\n1 1\n2 2\n3 3\n1 2\n2 1\n3 1\n1 3\n3 2\n2 3\n') == '64\n'
    assert solve('10\n504155727 -77293021\n-155983273 -43296260\n-548837441 -43296260\n88335251 -77293021\n970294418 -43296260\n-155983273 850521645\n-852404258 -77293021\n518823261 -77293021\n-89661323 -43296260\n-155983273 -406914114\n') == '3937\n'
    assert solve('30\n4 3\n4 0\n0 -1\n-2 4\n3 4\n-1 1\n-3 -2\n-2 0\n-1 2\n3 -4\n-3 2\n1 -4\n-4 -4\n2 -1\n1 -2\n1 -1\n1 2\n3 0\n-2 1\n3 -3\n-4 -2\n2 -4\n1 3\n3 -1\n-2 2\n0 -4\n-2 3\n-4 2\n-1 3\n3 2\n') == '262144\n'
    assert solve('4\n2 1\n0 2\n-2 1\n0 0\n') == '49\n'
    assert solve('6\n-2 1\n-1 -2\n-2 -2\n-2 2\n1 2\n2 -2\n') == '127\n'
    assert solve('6\n1 -2\n-2 -1\n-1 1\n1 2\n0 -1\n-2 0\n') == '315\n'
    assert solve('4\n1 0\n0 0\n0 1\n1 -1\n') == '31\n'
    assert solve('4\n1 -2\n2 1\n-1 2\n0 1\n') == '63\n'
    assert solve('7\n0 0\n2 2\n-2 2\n-1 2\n-1 -2\n-2 -2\n-2 -1\n') == '192\n'
    assert solve('4\n-2 -1\n0 0\n1 -2\n1 0\n') == '45\n'
    assert solve('3\n2 0\n2 1\n1 -2\n') == '21\n'
    assert solve('6\n-1 2\n0 -1\n-1 -2\n0 1\n-1 0\n1 0\n') == '217\n'
    assert solve('6\n0 2\n-1 1\n1 -2\n2 1\n-2 1\n-2 0\n') == '279\n'
    print('OK')

if __name__ == '__main__':
    main()
