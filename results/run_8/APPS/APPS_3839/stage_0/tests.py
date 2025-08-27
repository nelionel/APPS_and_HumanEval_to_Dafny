import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n') == '0 0\n1 0\n1 3\n2 0\n'
    assert solve('7\n') == '0 0\n1 0\n1 3\n2 0\n3 0\n3 3\n4 0\n'
    assert solve('11\n') == '0 0\n1 0\n1 3\n2 0\n3 0\n3 3\n4 0\n5 0\n5 3\n6 0\n7 0\n'
    assert solve('12\n') == '0 0\n1 0\n1 3\n2 0\n3 0\n3 3\n4 0\n5 0\n5 3\n6 0\n7 0\n7 3\n'
    assert solve('20\n') == '0 0\n1 0\n1 3\n2 0\n3 0\n3 3\n4 0\n5 0\n5 3\n6 0\n7 0\n7 3\n8 0\n9 0\n9 3\n10 0\n11 0\n11 3\n12 0\n13 0\n'
    assert solve('22\n') == '0 0\n1 0\n1 3\n2 0\n3 0\n3 3\n4 0\n5 0\n5 3\n6 0\n7 0\n7 3\n8 0\n9 0\n9 3\n10 0\n11 0\n11 3\n12 0\n13 0\n13 3\n14 0\n'
    assert solve('25\n') == '0 0\n1 0\n1 3\n2 0\n3 0\n3 3\n4 0\n5 0\n5 3\n6 0\n7 0\n7 3\n8 0\n9 0\n9 3\n10 0\n11 0\n11 3\n12 0\n13 0\n13 3\n14 0\n15 0\n15 3\n16 0\n'
    assert solve('27\n') == '0 0\n1 0\n1 3\n2 0\n3 0\n3 3\n4 0\n5 0\n5 3\n6 0\n7 0\n7 3\n8 0\n9 0\n9 3\n10 0\n11 0\n11 3\n12 0\n13 0\n13 3\n14 0\n15 0\n15 3\n16 0\n17 0\n17 3\n'
    assert solve('13\n') == '0 0\n1 0\n1 3\n2 0\n3 0\n3 3\n4 0\n5 0\n5 3\n6 0\n7 0\n7 3\n8 0\n'
    assert solve('14\n') == '0 0\n1 0\n1 3\n2 0\n3 0\n3 3\n4 0\n5 0\n5 3\n6 0\n7 0\n7 3\n8 0\n9 0\n'
    assert solve('15\n') == '0 0\n1 0\n1 3\n2 0\n3 0\n3 3\n4 0\n5 0\n5 3\n6 0\n7 0\n7 3\n8 0\n9 0\n9 3\n'
    assert solve('16\n') == '0 0\n1 0\n1 3\n2 0\n3 0\n3 3\n4 0\n5 0\n5 3\n6 0\n7 0\n7 3\n8 0\n9 0\n9 3\n10 0\n'
    assert solve('17\n') == '0 0\n1 0\n1 3\n2 0\n3 0\n3 3\n4 0\n5 0\n5 3\n6 0\n7 0\n7 3\n8 0\n9 0\n9 3\n10 0\n11 0\n'
    assert solve('18\n') == '0 0\n1 0\n1 3\n2 0\n3 0\n3 3\n4 0\n5 0\n5 3\n6 0\n7 0\n7 3\n8 0\n9 0\n9 3\n10 0\n11 0\n11 3\n'
    assert solve('19\n') == '0 0\n1 0\n1 3\n2 0\n3 0\n3 3\n4 0\n5 0\n5 3\n6 0\n7 0\n7 3\n8 0\n9 0\n9 3\n10 0\n11 0\n11 3\n12 0\n'
    assert solve('8\n') == '0 0\n1 0\n1 3\n2 0\n3 0\n3 3\n4 0\n5 0\n'
    assert solve('10\n') == '0 0\n1 0\n1 3\n2 0\n3 0\n3 3\n4 0\n5 0\n5 3\n6 0\n'
    assert solve('21\n') == '0 0\n1 0\n1 3\n2 0\n3 0\n3 3\n4 0\n5 0\n5 3\n6 0\n7 0\n7 3\n8 0\n9 0\n9 3\n10 0\n11 0\n11 3\n12 0\n13 0\n13 3\n'
    assert solve('1\n') == '0 0\n'
    assert solve('30\n') == '0 0\n1 0\n1 3\n2 0\n3 0\n3 3\n4 0\n5 0\n5 3\n6 0\n7 0\n7 3\n8 0\n9 0\n9 3\n10 0\n11 0\n11 3\n12 0\n13 0\n13 3\n14 0\n15 0\n15 3\n16 0\n17 0\n17 3\n18 0\n19 0\n19 3\n'
    print('OK')

if __name__ == '__main__':
    main()
