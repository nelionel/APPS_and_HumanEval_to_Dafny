import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n4980\n7980\n6980\n') == '15950\n'
    assert solve('4\n4320\n4320\n4320\n4320\n') == '15120\n'
    assert solve('2\n100\n100\n') == '150\n'
    assert solve('10\n10000\n10000\n10000\n10000\n10000\n10000\n10000\n10000\n10000\n10000\n') == '95000\n'
    assert solve('5\n958\n5068\n2200\n8118\n4030\n') == '16315\n'
    assert solve('6\n798\n3972\n7548\n2966\n4556\n1280\n') == '17346\n'
    assert solve('7\n7132\n5170\n808\n8052\n806\n3680\n3820\n') == '25442\n'
    assert solve('8\n3468\n1436\n912\n5896\n2266\n1140\n8584\n3722\n') == '23132\n'
    assert solve('9\n6126\n5482\n9198\n9274\n2166\n2424\n1954\n2018\n1226\n') == '35231\n'
    assert solve('10\n8830\n106\n9248\n6388\n3562\n7160\n8452\n3486\n5802\n9228\n') == '57638\n'
    print('OK')

if __name__ == '__main__':
    main()
