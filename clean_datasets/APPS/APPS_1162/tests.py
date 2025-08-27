import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 6 3\n') == '124780545\n'
    assert solve('5 20 11\n') == '1\n'
    assert solve('10 30 10\n') == '85932500\n'
    assert solve('100 0 0\n') == '828542813\n'
    assert solve('100 1 0\n') == '828542813\n'
    assert solve('1 5000 0\n') == '1\n'
    assert solve('1 5000 4999\n') == '1\n'
    assert solve('2 4999 0\n') == '499122177\n'
    assert solve('83 2813 123\n') == '758958584\n'
    assert solve('100 5000 5000\n') == '1\n'
    assert solve('100 5000 30\n') == '860412292\n'
    assert solve('100 5000 0\n') == '828542813\n'
    assert solve('1 0 0\n') == '1\n'
    assert solve('1 1 0\n') == '1\n'
    assert solve('2 1 0\n') == '499122177\n'
    assert solve('45 2315 860\n') == '256332294\n'
    assert solve('69 813 191\n') == '367363860\n'
    assert solve('93 2364 1182\n') == '952630216\n'
    assert solve('21 862 387\n') == '910580465\n'
    assert solve('45 886 245\n') == '23345522\n'
    print('OK')

if __name__ == '__main__':
    main()
