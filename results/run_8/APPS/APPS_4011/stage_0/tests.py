import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1337\n1 2 5 4 6 6 3 1 9\n') == '1557\n'
    assert solve('5\n11111\n9 8 7 6 5 4 3 2 1\n') == '99999\n'
    assert solve('2\n33\n1 1 1 1 1 1 1 1 1\n') == '33\n'
    assert solve('4\n1234\n1 1 4 5 1 1 1 1 1\n') == '1245\n'
    assert solve('6\n912349\n1 1 4 5 1 1 1 1 1\n') == '912459\n'
    assert solve('1\n5\n1 2 3 4 5 6 7 8 9\n') == '5\n'
    assert solve('2\n51\n1 2 5 4 6 6 3 1 9\n') == '61\n'
    assert solve('2\n51\n1 2 3 4 5 6 7 8 9\n') == '51\n'
    assert solve('3\n738\n3 7 4 9 4 6 7 3 3\n') == '748\n'
    assert solve('9\n193787726\n5 5 8 9 4 5 2 9 1\n') == '593787726\n'
    assert solve('4\n1733\n1 2 5 4 6 6 3 1 9\n') == '1755\n'
    assert solve('15\n164563457334873\n4 3 3 3 6 6 8 8 5\n') == '464563457334873\n'
    assert solve('1\n9\n2 3 4 5 6 7 8 9 1\n') == '9\n'
    assert solve('8\n71222655\n8 4 8 9 7 6 6 4 8\n') == '78444677\n'
    assert solve('7\n6545161\n7 2 3 5 9 6 8 1 3\n') == '6959767\n'
    assert solve('4\n4444\n2 1 4 3 6 5 8 9 7\n') == '4444\n'
    assert solve('5\n77372\n1 4 7 7 9 1 9 9 7\n') == '99794\n'
    assert solve('2\n33\n4 5 5 8 7 7 5 4 4\n') == '55\n'
    assert solve('3\n931\n4 7 8 6 2 4 3 1 2\n') == '984\n'
    assert solve('1\n2\n9 7 6 2 2 6 2 4 4\n') == '7\n'
    print('OK')

if __name__ == '__main__':
    main()
