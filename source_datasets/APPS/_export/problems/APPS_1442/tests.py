import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 2\nB 10 3\nS 50 2\nS 40 1\nS 50 6\nB 20 4\nB 25 10\n') == 'S 50 8\nS 40 1\nB 25 10\nB 20 4\n'
    assert solve('2 1\nB 7523 5589\nS 69799 1711\n') == 'S 69799 1711\nB 7523 5589\n'
    assert solve('1 1\nB 48259 991\n') == 'B 48259 991\n'
    assert solve('1 50\nB 47828 7726\n') == 'B 47828 7726\n'
    assert solve('1 1\nS 95992 7257\n') == 'S 95992 7257\n'
    assert solve('1 50\nS 72218 8095\n') == 'S 72218 8095\n'
    assert solve('2 50\nB 758 9290\nS 86168 3367\n') == 'S 86168 3367\nB 758 9290\n'
    assert solve('3 3\nB 5878 1568\nS 60238 4895\nS 76276 1905\n') == 'S 76276 1905\nS 60238 4895\nB 5878 1568\n'
    assert solve('6 2\nB 0 1\nS 1 1\nS 1 1\nS 1 1\nB 0 1\nB 0 1\n') == 'S 1 3\nB 0 3\n'
    assert solve('2 2\nS 1 1\nB 0 2\n') == 'S 1 1\nB 0 2\n'
    assert solve('2 1\nS 10 1\nB 0 1\n') == 'S 10 1\nB 0 1\n'
    assert solve('2 10\nB 0 1\nS 100000 1\n') == 'S 100000 1\nB 0 1\n'
    assert solve('2 1\nS 1 1\nB 0 1\n') == 'S 1 1\nB 0 1\n'
    assert solve('2 1\nB 0 100\nS 1 100\n') == 'S 1 100\nB 0 100\n'
    assert solve('2 2\nB 0 3\nS 10 3\n') == 'S 10 3\nB 0 3\n'
    assert solve('2 10\nB 0 1\nS 1 1\n') == 'S 1 1\nB 0 1\n'
    assert solve('2 50\nB 2 5\nB 0 1\n') == 'B 2 5\nB 0 1\n'
    print('OK')

if __name__ == '__main__':
    main()
