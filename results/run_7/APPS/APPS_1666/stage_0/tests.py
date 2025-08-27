import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2 1 1\n') == '3\n2 1\n3 1\n3 2\n'
    assert solve('2 4 2 2\n') == '0\n'
    assert solve('1 1 1 1\n') == '0\n'
    assert solve('4 5 2 3\n') == '1\n4 3\n'
    assert solve('10 6 3 4\n') == '15\n5 4\n6 4\n6 5\n7 4\n7 5\n7 6\n8 4\n8 5\n8 6\n9 4\n9 5\n9 6\n10 4\n10 5\n10 6\n'
    assert solve('10 10 1 1\n') == '45\n2 1\n3 1\n3 2\n4 1\n4 2\n4 3\n5 1\n5 2\n5 3\n5 4\n6 1\n6 2\n6 3\n6 4\n6 5\n7 1\n7 2\n7 3\n7 4\n7 5\n7 6\n8 1\n8 2\n8 3\n8 4\n8 5\n8 6\n8 7\n9 1\n9 2\n9 3\n9 4\n9 5\n9 6\n9 7\n9 8\n10 1\n10 2\n10 3\n10 4\n10 5\n10 6\n10 7\n10 8\n10 9\n'
    assert solve('9 7 4 7\n') == '2\n8 7\n9 7\n'
    assert solve('5 5 3 2\n') == '6\n3 2\n4 2\n4 3\n5 2\n5 3\n5 4\n'
    assert solve('10 10 1 1\n') == '45\n2 1\n3 1\n3 2\n4 1\n4 2\n4 3\n5 1\n5 2\n5 3\n5 4\n6 1\n6 2\n6 3\n6 4\n6 5\n7 1\n7 2\n7 3\n7 4\n7 5\n7 6\n8 1\n8 2\n8 3\n8 4\n8 5\n8 6\n8 7\n9 1\n9 2\n9 3\n9 4\n9 5\n9 6\n9 7\n9 8\n10 1\n10 2\n10 3\n10 4\n10 5\n10 6\n10 7\n10 8\n10 9\n'
    assert solve('20 10 1 8\n') == '33\n9 8\n10 8\n10 9\n11 8\n11 9\n11 10\n12 8\n12 9\n12 10\n13 8\n13 9\n13 10\n14 8\n14 9\n14 10\n15 8\n15 9\n15 10\n16 8\n16 9\n16 10\n17 8\n17 9\n17 10\n18 8\n18 9\n18 10\n19 8\n19 9\n19 10\n20 8\n20 9\n20 10\n'
    assert solve('10 20 4 6\n') == '10\n7 6\n8 6\n8 7\n9 6\n9 7\n9 8\n10 6\n10 7\n10 8\n10 9\n'
    assert solve('100 90 100 83\n') == '8\n100 83\n100 84\n100 85\n100 86\n100 87\n100 88\n100 89\n100 90\n'
    assert solve('70 80 30 80\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
