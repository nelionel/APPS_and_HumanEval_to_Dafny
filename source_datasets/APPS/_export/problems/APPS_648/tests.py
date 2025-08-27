import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 5\n') == '30\n'
    assert solve('2 3\n') == '25\n'
    assert solve('4 6\n') == '459\n'
    assert solve('6 3\n') == '171\n'
    assert solve('1 1\n') == '1\n'
    assert solve('10 1\n') == '55\n'
    assert solve('20 10\n') == '40326\n'
    assert solve('1000 10000\n') == '74133360011484445\n'
    assert solve('139 9252\n') == '1137907933561080\n'
    assert solve('859 8096\n') == '29032056230649780\n'
    assert solve('987 4237\n') == '5495451829240878\n'
    assert solve('411 3081\n') == '366755153481948\n'
    assert solve('539 9221\n') == '16893595018603386\n'
    assert solve('259 770\n') == '2281741798549\n'
    assert solve('387 5422\n') == '1771610559998400\n'
    assert solve('515 1563\n') == '75233740231341\n'
    assert solve('939 407\n') == '4438222781916\n'
    assert solve('518 6518\n') == '5511730799718825\n'
    assert solve('646 1171\n') == '49802404050106\n'
    assert solve('70 7311\n') == '142915220249910\n'
    print('OK')

if __name__ == '__main__':
    main()
