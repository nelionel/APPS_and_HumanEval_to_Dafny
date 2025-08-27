import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n4\n1000000000\n') == '-4\n499999998352516354\n'
    assert solve('10\n1\n2\n3\n4\n5\n6\n7\n8\n9\n10\n') == '-1\n-3\n0\n-4\n1\n7\n14\n6\n15\n25\n'
    assert solve('10\n10\n9\n47\n33\n99\n83\n62\n1\n100\n53\n') == '25\n15\n1002\n435\n4696\n3232\n1827\n-1\n4796\n1305\n'
    assert solve('1\n16\n') == '74\n'
    assert solve('13\n1\n19\n31\n19\n19\n92\n74\n69\n32\n32\n91\n42\n73\n') == '-1\n128\n434\n128\n128\n4024\n2521\n2161\n402\n402\n3932\n777\n2447\n'
    assert solve('1\n16383\n') == '134176770\n'
    assert solve('16\n100100\n100100\n100100\n100100\n100100\n100100\n100100\n100100\n100100\n100100\n100100\n100100\n100100\n100100\n100100\n100100\n') == '5009792908\n5009792908\n5009792908\n5009792908\n5009792908\n5009792908\n5009792908\n5009792908\n5009792908\n5009792908\n5009792908\n5009792908\n5009792908\n5009792908\n5009792908\n5009792908\n'
    assert solve('1\n414234\n') == '85794061921\n'
    assert solve('1\n414232\n') == '85793233454\n'
    assert solve('3\n414231\n414231\n414231\n') == '85792819222\n85792819222\n85792819222\n'
    assert solve('1\n121\n') == '7127\n'
    print('OK')

if __name__ == '__main__':
    main()
