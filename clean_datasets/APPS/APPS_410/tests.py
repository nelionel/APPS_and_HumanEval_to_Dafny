import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n1 2 2 2 1 2\n2\n5 5\n') == 'YES\n2 L\n1 R\n4 L\n3 L\n'
    assert solve('5\n1 2 3 4 5\n1\n15\n') == 'YES\n5 L\n4 L\n3 L\n2 L\n'
    assert solve('5\n1 1 1 3 3\n3\n2 1 6\n') == 'NO'
    assert solve('5\n1 1 1 1 2\n3\n1 1 4\n') == 'YES\n5 L\n4 L\n'
    assert solve('5\n1 1 1 1 1\n4\n1 1 2 1\n') == 'NO'
    assert solve('6\n2 1 2 2 1 2\n2\n5 5\n') == 'YES\n3 L\n2 L\n4 L\n3 L\n'
    assert solve('8\n2 5 3 1 4 2 3 4\n3\n10 6 8\n') == 'NO'
    assert solve('1\n959139\n1\n470888\n') == 'NO'
    assert solve('3\n2 2 1\n1\n5\n') == 'YES\n2 R\n2 L\n'
    assert solve('3\n1 2 2\n1\n5\n') == 'YES\n2 L\n1 R\n'
    assert solve('5\n1 2 3 4 5\n1\n10\n') == 'NO'
    assert solve('5\n325539 329221 106895 882089 718673\n5\n699009 489855 430685 939232 282330\n') == 'NO'
    assert solve('10\n30518 196518 274071 359971 550121 204862 843967 173607 619138 690754\n3\n171337 183499 549873\n') == 'NO'
    assert solve('3\n2 1 1\n1\n3\n') == 'NO'
    assert solve('4\n2 2 2 1\n3\n2 2 2\n') == 'NO'
    assert solve('3\n1 2 3\n1\n3\n') == 'NO'
    assert solve('2\n1 2\n2\n3 1\n') == 'NO'
    assert solve('5\n3 3 2 2 1\n2\n8 3\n') == 'YES\n2 R\n2 L\n2 R\n'
    assert solve('3\n3 2 5\n1\n10\n') == 'YES\n3 L\n2 L\n'
    assert solve('3\n1 5 1\n1\n6\n') == 'NO'
    print('OK')

if __name__ == '__main__':
    main()
