import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 0\n') == '9\n'
    assert solve('3 1\n2 > 3\n') == '1\n'
    assert solve('4 1\n3 = 6\n') == '3\n'
    assert solve('5 2\n1 < 2\n9 > 10\n') == '27\n'
    assert solve('35 0\n') == '16677181699666569\n'
    assert solve('10 5\n17 <= 10\n16 >= 18\n9 > 18\n8 = 8\n6 >= 13\n') == '6804\n'
    assert solve('5 2\n1 = 10\n2 = 9\n') == '9\n'
    assert solve('3 3\n1 = 2\n3 = 4\n5 = 6\n') == '4\n'
    assert solve('4 3\n2 > 3\n4 > 5\n6 > 7\n') == '1\n'
    assert solve('1 1\n1 > 2\n') == '0\n'
    assert solve('1 1\n1 <= 2\n') == '1\n'
    assert solve('5 3\n2 > 10\n4 > 8\n3 = 6\n') == '5\n'
    assert solve('5 3\n2 <= 4\n6 <= 7\n5 > 6\n') == '11\n'
    assert solve('8 5\n2 <= 4\n5 > 10\n3 < 9\n4 = 8\n12 >= 16\n') == '0\n'
    assert solve('5 5\n10 <= 8\n5 >= 7\n10 < 4\n5 = 5\n10 <= 2\n') == '40\n'
    assert solve('6 2\n3 <= 7\n6 >= 10\n') == '153\n'
    assert solve('5 10\n5 >= 8\n3 > 9\n5 >= 9\n5 = 6\n8 <= 3\n6 > 9\n3 < 1\n1 >= 9\n2 > 3\n8 <= 1\n') == '1\n'
    assert solve('5 8\n8 = 9\n7 >= 7\n3 <= 9\n4 > 10\n5 >= 1\n7 = 7\n2 < 6\n4 <= 7\n') == '8\n'
    assert solve('10 5\n11 >= 18\n1 > 10\n15 >= 19\n15 <= 13\n2 > 6\n') == '9\n'
    assert solve('20 50\n26 <= 22\n32 >= 40\n32 < 14\n2 > 22\n5 >= 34\n33 <= 19\n17 > 35\n14 >= 22\n35 < 25\n6 > 7\n2 >= 1\n35 <= 28\n35 < 34\n27 <= 15\n13 > 20\n9 >= 25\n8 > 22\n18 < 8\n12 >= 2\n2 > 24\n14 = 15\n5 >= 17\n29 <= 26\n25 > 28\n3 >= 35\n8 > 3\n31 < 7\n36 = 36\n39 <= 7\n35 < 18\n18 <= 4\n26 < 17\n20 >= 30\n14 <= 12\n35 < 8\n5 > 28\n22 <= 1\n19 >= 22\n13 < 9\n25 <= 2\n3 > 37\n40 < 4\n40 <= 2\n26 >= 33\n3 > 26\n25 >= 32\n13 > 14\n18 < 10\n16 = 1\n9 <= 7\n') == '16\n'
    print('OK')

if __name__ == '__main__':
    main()
