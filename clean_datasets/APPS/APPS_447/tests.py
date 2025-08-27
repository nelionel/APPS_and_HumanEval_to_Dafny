import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 6\n10\n99\n') == '8\n'
    assert solve('2 0\n1\n9\n') == '4\n'
    assert solve('19 7\n1000\n9999\n') == '6\n'
    assert solve('9 4\n33\n52\n') == '0\n'
    assert solve('10 8\n18\n59\n') == '0\n'
    assert solve('43 3\n587\n850\n') == '1\n'
    assert solve('65 3\n3436\n3632\n') == '0\n'
    assert solve('850 8\n55735\n94089\n') == '0\n'
    assert solve('590 6\n428671\n715453\n') == '0\n'
    assert solve('1053 8\n1539368\n3362621\n') == '0\n'
    assert solve('477 9\n3062053\n6465858\n') == '6\n'
    assert solve('1901 9\n1941695\n3314270\n') == '0\n'
    assert solve('29 0\n1649127\n6241670\n') == '126\n'
    assert solve('566 3\n6372451659957700362854162843720623142601337360014410221724168092176479911659703538545016668832338549\n7969973326176891147525183958122002014921396842270051000646823226374743898663307171214245111949604186\n') == '0\n'
    assert solve('1286 5\n1886373541983002858974907276497223649072414883083336663541044958378875954171855070620868427474284001\n4050983123791059817478363830631049287126338893626273758612677264947268375965600848751800494833017145\n') == '0\n'
    assert solve('2 5\n1762712\n8121765\n') == '2025\n'
    assert solve('2 2\n12\n12\n') == '1\n'
    assert solve('2 0\n10\n10\n') == '1\n'
    assert solve('2 6\n46\n46\n') == '1\n'
    assert solve('2 0\n10\n20\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
