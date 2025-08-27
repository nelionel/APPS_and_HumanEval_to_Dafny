import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1\n') == '1\n'
    assert solve('3 2\n') == '24\n'
    assert solve('5 3\n') == '800\n'
    assert solve('12 4\n') == '8067072\n'
    assert solve('20 5\n') == '87486873\n'
    assert solve('522 4575\n') == '558982611\n'
    assert solve('1426 4445\n') == '503519668\n'
    assert solve('81 3772\n') == '420178413\n'
    assert solve('629 3447\n') == '989788663\n'
    assert solve('2202 3497\n') == '682330518\n'
    assert solve('2775 4325\n') == '434053861\n'
    assert solve('3982 4784\n') == '987043323\n'
    assert solve('2156 3417\n') == '216656956\n'
    assert solve('902 1932\n') == '78732216\n'
    assert solve('728 3537\n') == '957098547\n'
    assert solve('739 3857\n') == '836213774\n'
    assert solve('1918 4211\n') == '972992457\n'
    assert solve('3506 4679\n') == '130374558\n'
    assert solve('1000000000 5000\n') == '642932262\n'
    assert solve('2500 5000\n') == '416584034\n'
    print('OK')

if __name__ == '__main__':
    main()
