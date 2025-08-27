import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3\n1 5\n2 3\n') == '8\n'
    assert solve('5 10\n3 20\n2 20\n1 20\n4 20\n5 20\n') == '60\n'
    assert solve('10 3000\n1 2522\n4 445\n8 1629\n5 772\n9 2497\n6 81\n3 426\n7 1447\n2 575\n10 202\n') == '10596\n'
    assert solve('5 3000\n5 772\n1 2522\n2 575\n4 445\n3 426\n') == '4740\n'
    assert solve('2 1500\n2 575\n1 2522\n') == '3097\n'
    assert solve('12 2856\n9 2728\n8 417\n3 1857\n10 1932\n1 775\n12 982\n9 1447\n1 426\n7 2918\n11 2522\n10 2497\n9 772\n') == '18465\n'
    assert solve('24 1524\n16 934\n23 1940\n21 1447\n20 417\n24 1340\n22 1932\n13 775\n19 2918\n12 2355\n9 593\n11 2676\n3 1857\n16 868\n13 426\n18 1679\n22 991\n9 2728\n10 2497\n16 1221\n9 772\n23 2522\n24 982\n12 1431\n18 757\n') == '25893\n'
    assert solve('1 10\n3000 30\n') == '20\n'
    assert solve('2 1\n30 3\n31 2\n') == '3\n'
    assert solve('4 2061\n1 426\n3 2522\n1 772\n1 1447\n') == '5167\n'
    assert solve('2 1\n1 1\n1 1\n') == '2\n'
    assert solve('1 10\n3000 20\n') == '20\n'
    assert solve('1 1000\n3000 2000\n') == '2000\n'
    assert solve('2 100\n3000 100\n3000 100\n') == '200\n'
    assert solve('2 3\n1 6\n3 6\n') == '12\n'
    assert solve('1 40\n3000 42\n') == '42\n'
    assert solve('1 100\n3000 200\n') == '200\n'
    assert solve('1 50\n3000 100\n') == '100\n'
    assert solve('1 1\n3000 2\n') == '2\n'
    assert solve('2 3000\n3000 3000\n3000 3000\n') == '6000\n'
    print('OK')

if __name__ == '__main__':
    main()
