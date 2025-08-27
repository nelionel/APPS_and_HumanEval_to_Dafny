import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1\n') == '1\n'
    assert solve('17 2\n') == '262144\n'
    assert solve('2000 1000\n') == '674286644\n'
    assert solve('12 4\n') == '34944\n'
    assert solve('1058 839\n') == '176907232\n'
    assert solve('36 36\n') == '93302951\n'
    assert solve('177 115\n') == '912372337\n'
    assert solve('1 1\n') == '1\n'
    assert solve('4 1\n') == '4\n'
    assert solve('18 7\n') == '68913152\n'
    assert solve('44 24\n') == '228560302\n'
    assert solve('1899 1672\n') == '28208936\n'
    assert solve('11 5\n') == '20384\n'
    assert solve('13 13\n') == '208012\n'
    assert solve('1862 1782\n') == '833498751\n'
    assert solve('151 51\n') == '929507120\n'
    assert solve('1981 668\n') == '523694290\n'
    assert solve('536 485\n') == '419105982\n'
    assert solve('1999 686\n') == '569569444\n'
    assert solve('2000 546\n') == '403479603\n'
    print('OK')

if __name__ == '__main__':
    main()
