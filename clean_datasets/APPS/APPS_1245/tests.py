import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 1\n1 1\n1 1\n1 1\n') == '()()()()\n'
    assert solve('3\n5 5\n3 3\n1 1\n') == '((()))\n'
    assert solve('3\n5 5\n3 3\n2 2\n') == 'IMPOSSIBLE\n'
    assert solve('3\n2 3\n1 4\n1 4\n') == '(())()\n'
    assert solve('6\n1 5\n2 4\n1 1\n1 1\n1 1\n1 1\n') == '()(())()()()\n'
    assert solve('3\n1 4\n2 2\n1 1\n') == 'IMPOSSIBLE\n'
    assert solve('5\n1 3\n2 5\n3 4\n1 2\n1 9\n') == '()((()))()\n'
    assert solve('2\n3 3\n3 3\n') == 'IMPOSSIBLE\n'
    assert solve('1\n1 1\n') == '()\n'
    assert solve('10\n9 9\n5 5\n1 1\n1 1\n13 13\n11 11\n1 1\n5 5\n1 1\n1 1\n') == 'IMPOSSIBLE\n'
    assert solve('50\n97 97\n61 61\n59 59\n29 29\n13 13\n7 7\n5 5\n3 3\n1 1\n3 3\n1 1\n13 13\n11 11\n9 9\n3 3\n1 1\n1 1\n1 1\n27 27\n25 25\n1 1\n21 21\n19 19\n17 17\n15 15\n5 5\n1 1\n1 1\n7 7\n1 1\n3 3\n1 1\n15 15\n13 13\n1 1\n9 9\n7 7\n5 5\n3 3\n1 1\n15 15\n5 5\n1 1\n1 1\n3 3\n1 1\n1 1\n1 1\n1 1\n1 1\n') == '((((((((())))(()))((((())()()))))((()(((((()())(()(()))))))))))((()((((()))))))((()())(())()())())()\n'
    assert solve('1\n1 1\n') == '()\n'
    assert solve('2\n2 2\n1 1\n') == 'IMPOSSIBLE\n'
    assert solve('3\n1 5\n1 5\n1 3\n') == '()()()\n'
    assert solve('4\n4 4\n1 1\n2 2\n2 2\n') == 'IMPOSSIBLE\n'
    assert solve('5\n2 9\n3 8\n5 5\n1 9\n1 9\n') == '(((()())))\n'
    assert solve('6\n11 11\n2 2\n1 1\n1 1\n1 6\n2 6\n') == 'IMPOSSIBLE\n'
    assert solve('7\n2 2\n7 7\n6 7\n1 3\n2 2\n3 3\n2 2\n') == 'IMPOSSIBLE\n'
    assert solve('8\n10 10\n9 10\n1 1\n2 2\n1 1\n1 1\n8 9\n1 3\n') == 'IMPOSSIBLE\n'
    assert solve('9\n11 13\n3 4\n3 3\n3 3\n2 2\n2 3\n3 4\n1 4\n3 3\n') == 'IMPOSSIBLE\n'
    print('OK')

if __name__ == '__main__':
    main()
