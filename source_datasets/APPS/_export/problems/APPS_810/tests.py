import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 3 3\n') == '1\n'
    assert solve('2 3 10\n') == '165\n'
    assert solve('6 8 14215\n') == '651581472\n'
    assert solve('4 9 104671\n') == '329390901\n'
    assert solve('6 7 78755\n') == '0\n'
    assert solve('1 8 265\n') == '461320265\n'
    assert solve('3 9 37413\n') == '461358757\n'
    assert solve('1 7 49055\n') == '461364774\n'
    assert solve('3 4 11028\n') == '461668105\n'
    assert solve('2 6 32377\n') == '887598327\n'
    assert solve('3 5 80791\n') == '999993599\n'
    assert solve('4 8 11857\n') == '999991923\n'
    assert solve('1 3 10785\n') == '999952603\n'
    assert solve('4 6 11808\n') == '999925731\n'
    assert solve('1 2 11857\n') == '999991923\n'
    assert solve('2 4 88193\n') == '999976846\n'
    assert solve('1 4 37226\n') == '999970594\n'
    assert solve('2 5 53049\n') == '259705254\n'
    assert solve('3 6 1000000\n') == '786609214\n'
    assert solve('7 9 999999\n') == '53911803\n'
    print('OK')

if __name__ == '__main__':
    main()
