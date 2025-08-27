import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n(((())\n') == '3\n'
    assert solve('6\n()()()\n') == '0\n'
    assert solve('1\n)\n') == '0\n'
    assert solve('8\n)))(((((\n') == '0\n'
    assert solve('10\n))()))((()\n') == '0\n'
    assert solve('2\n((\n') == '1\n'
    assert solve('2\n))\n') == '1\n'
    assert solve('4\n())(\n') == '0\n'
    assert solve('4\n))))\n') == '0\n'
    assert solve('6\n))((((\n') == '0\n'
    assert solve('12\n()()))())()(\n') == '0\n'
    assert solve('9\n(((()((()\n') == '0\n'
    assert solve('10\n)())((()((\n') == '0\n'
    assert solve('17\n))((()(((()()))()\n') == '0\n'
    assert solve('8\n())(((()\n') == '0\n'
    assert solve('8\n())()(((\n') == '0\n'
    assert solve('4\n)(((\n') == '0\n'
    assert solve('10\n)(()()(()(\n') == '0\n'
    assert solve('16\n((())()((()()(()\n') == '0\n'
    assert solve('20\n(())(()((((()())()((\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
