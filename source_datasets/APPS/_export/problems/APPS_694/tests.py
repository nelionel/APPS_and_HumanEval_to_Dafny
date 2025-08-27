import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('116401024\n97 1024\n') == 'YES\n11640\n1024\n'
    assert solve('284254589153928171911281811000\n1009 1000\n') == 'YES\n2842545891539\n28171911281811000\n'
    assert solve('120\n12 1\n') == 'NO\n'
    assert solve('604\n6 4\n') == 'YES\n60\n4\n'
    assert solve('2108\n7 8\n') == 'YES\n210\n8\n'
    assert solve('7208\n10 1\n') == 'YES\n720\n8\n'
    assert solve('97502821\n25 91\n') == 'YES\n9750\n2821\n'
    assert solve('803405634\n309 313\n') == 'YES\n80340\n5634\n'
    assert solve('15203400\n38 129\n') == 'NO\n'
    assert solve('8552104774\n973 76\n') == 'NO\n'
    assert solve('2368009434\n320 106\n') == 'YES\n236800\n9434\n'
    assert solve('425392502895812\n4363 2452\n') == 'YES\n42539250\n2895812\n'
    assert solve('142222201649130\n4854 7853\n') == 'YES\n14222220\n1649130\n'
    assert solve('137871307228140\n9375 9092\n') == 'NO\n'
    assert solve('8784054131798916\n9 61794291\n') == 'YES\n87840\n54131798916\n'
    assert solve('24450015102786098\n75 55729838\n') == 'YES\n244500\n15102786098\n'
    assert solve('100890056766780885\n177 88010513\n') == 'YES\n1008900\n56766780885\n'
    assert solve('2460708054301924950\n9428 85246350\n') == 'YES\n24607080\n54301924950\n'
    assert solve('39915186055525904358\n90102 63169402\n') == 'YES\n399151860\n55525904358\n'
    assert solve('199510140021146591389\n458644 28692797\n') == 'YES\n1995101400\n21146591389\n'
    print('OK')

if __name__ == '__main__':
    main()
