import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1000 15 80\n') == 'Yes\n'
    assert solve('2000 20 100\n') == 'Yes\n'
    assert solve('10000 1 1\n') == 'No\n'
    assert solve('1050 10 100\n') == 'No\n'
    assert solve('1001 10 100\n') == 'No\n'
    assert solve('1000 10 100\n') == 'Yes\n'
    assert solve('999 10 100\n') == 'Yes\n'
    assert solve('950 10 100\n') == 'Yes\n'
    assert solve('1 1 1\n') == 'Yes\n'
    assert solve('1 10000 10000\n') == 'Yes\n'
    assert solve('522 4575 6426\n') == 'Yes\n'
    assert solve('9445 8772 81\n') == 'Yes\n'
    assert solve('3447 629 3497\n') == 'Yes\n'
    assert solve('7202 7775 4325\n') == 'Yes\n'
    assert solve('3982 4784 8417\n') == 'Yes\n'
    assert solve('2156 1932 5902\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
