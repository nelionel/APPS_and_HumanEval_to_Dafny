import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 5\n3 4 U\n6 1 L\n2 5 L\n1 6 U\n4 3 U\n') == '4\n3\n2\n1\n2\n'
    assert solve('10 6\n2 9 U\n10 1 U\n1 10 U\n8 3 L\n10 1 L\n6 5 U\n') == '9\n1\n10\n6\n0\n2\n'
    assert solve('1 2\n1 1 L\n1 1 U\n') == '1\n0\n'
    assert solve('1000000000 1\n117117117 882882884 U\n') == '882882884\n'
    assert solve('10 10\n5 6 U\n4 7 U\n8 3 L\n8 3 L\n1 10 U\n9 2 U\n10 1 L\n10 1 L\n8 3 U\n8 3 U\n') == '6\n7\n3\n0\n10\n2\n1\n0\n0\n0\n'
    assert solve('15 7\n8 8 U\n6 10 L\n9 7 L\n3 13 L\n15 1 L\n13 3 U\n1 15 L\n') == '8\n6\n1\n3\n7\n2\n1\n'
    assert solve('20 10\n10 11 U\n12 9 U\n6 15 L\n17 4 U\n11 10 L\n7 14 L\n4 17 U\n2 19 L\n8 13 L\n14 7 U\n') == '11\n9\n6\n4\n1\n7\n2\n2\n8\n7\n'
    print('OK')

if __name__ == '__main__':
    main()
