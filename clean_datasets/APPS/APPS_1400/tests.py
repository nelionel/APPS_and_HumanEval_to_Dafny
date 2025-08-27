import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5\n2 2 2\n') == '750000007\n'
    assert solve('3 5\n2 1 2\n') == '125000003\n'
    assert solve('5 5\n1 1 1 2 2\n') == '437500006\n'
    assert solve('5 10\n2 2 2 2 1\n') == '875000010\n'
    assert solve('20 25\n1 1 1 1 1 1 2 2 1 1 2 1 2 2 1 2 1 1 2 2\n') == '846324940\n'
    assert solve('20 26\n1 2 1 1 1 2 1 1 2 2 2 1 2 1 2 1 1 2 2 1\n') == '509799974\n'
    assert solve('20 27\n1 2 1 2 1 2 1 2 2 1 2 2 1 2 2 2 1 1 2 1\n') == '867942829\n'
    assert solve('20 28\n2 1 1 2 2 1 2 2 2 1 2 1 1 1 1 2 1 1 2 1\n') == '81361785\n'
    assert solve('20 29\n2 2 1 2 2 1 1 1 2 2 2 2 2 2 1 1 2 2 2 2\n') == '468261735\n'
    assert solve('20 30\n2 1 1 2 1 1 1 1 2 1 1 1 1 1 2 2 1 1 1 2\n') == '888820671\n'
    assert solve('20 31\n2 2 1 2 1 1 2 1 2 2 1 2 1 2 1 1 1 2 1 2\n') == '153515832\n'
    assert solve('20 32\n2 1 1 1 1 2 2 2 1 1 1 1 2 1 2 1 2 2 2 1\n') == '240958232\n'
    assert solve('20 33\n1 1 1 1 1 2 1 1 1 2 1 1 1 2 2 2 2 1 2 1\n') == '165332813\n'
    assert solve('20 34\n2 2 2 1 2 1 2 2 2 2 1 2 2 2 2 1 1 1 2 2\n') == '676596661\n'
    assert solve('20 29\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '356287024\n'
    assert solve('20 30\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '310937903\n'
    assert solve('20 31\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '333612464\n'
    assert solve('1 1\n1\n') == '500000004\n'
    print('OK')

if __name__ == '__main__':
    main()
