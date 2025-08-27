import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == 'NO\n'
    assert solve('6\n') == 'YES\n2\n1 2\n1 3\n'
    assert solve('3\n') == 'NO\n'
    assert solve('4\n') == 'NO\n'
    assert solve('5\n') == 'NO\n'
    assert solve('7\n') == 'NO\n'
    assert solve('10895\n') == 'YES\n2\n1 5\n1743 2179\n'
    assert solve('16968\n') == 'YES\n2\n7 8\n265 2121\n'
    assert solve('18438\n') == 'YES\n2\n1 2\n4609 9219\n'
    assert solve('9589\n') == 'YES\n2\n16 43\n140 223\n'
    assert solve('16705\n') == 'YES\n2\n4 5\n668 3341\n'
    assert solve('2789\n') == 'NO\n'
    assert solve('15821\n') == 'YES\n2\n8 13\n468 1217\n'
    assert solve('96120064\n') == 'YES\n2\n219 256\n54267 375469\n'
    assert solve('49438110\n') == 'YES\n2\n1 2\n12359527 24719055\n'
    assert solve('32954134\n') == 'YES\n2\n1 2\n8238533 16477067\n'
    assert solve('71851857\n') == 'YES\n2\n1 3\n15967079 23950619\n'
    assert solve('6094109\n') == 'YES\n2\n5 7\n248739 870587\n'
    assert solve('77044770\n') == 'YES\n2\n1 2\n19261192 38522385\n'
    assert solve('58644781\n') == 'YES\n2\n11 13\n694021 4511137\n'
    print('OK')

if __name__ == '__main__':
    main()
