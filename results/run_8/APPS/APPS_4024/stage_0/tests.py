import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 5\nasdf\n') == '4\n'
    assert solve('5 6\naaaaa\n') == '15\n'
    assert solve('5 7\naaaaa\n') == '-1\n'
    assert solve('10 100\najihiushda\n') == '233\n'
    assert solve('1 2\nu\n') == '1\n'
    assert solve('1 5\nw\n') == '-1\n'
    assert solve('1 10\ns\n') == '-1\n'
    assert solve('1 25\no\n') == '-1\n'
    assert solve('1 50\ns\n') == '-1\n'
    assert solve('1 100\np\n') == '-1\n'
    assert solve('5 2\nufdpx\n') == '1\n'
    assert solve('5 5\nwnxcc\n') == '4\n'
    assert solve('5 10\nbzitq\n') == '13\n'
    assert solve('5 25\nwjsel\n') == '52\n'
    assert solve('5 50\nbhhaj\n') == '-1\n'
    assert solve('5 100\nnvyoj\n') == '-1\n'
    assert solve('10 2\nmllbxoykle\n') == '1\n'
    assert solve('10 5\nnrdmcxnnbb\n') == '4\n'
    assert solve('10 10\nhittmcsvmo\n') == '9\n'
    assert solve('10 25\nbpehfvamul\n') == '38\n'
    print('OK')

if __name__ == '__main__':
    main()
