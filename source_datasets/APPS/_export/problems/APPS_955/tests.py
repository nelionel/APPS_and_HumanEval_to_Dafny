import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n5 C\n6 B\n16 BAC\n4 A\n') == '15\n'
    assert solve('2\n10 AB\n15 BA\n') == '-1\n'
    assert solve('5\n10 A\n9 BC\n11 CA\n4 A\n5 B\n') == '13\n'
    assert solve('6\n100 A\n355 BCA\n150 BC\n160 AC\n180 B\n190 CA\n') == '250\n'
    assert solve('2\n5 BA\n11 CB\n') == '16\n'
    assert solve('2\n9 C\n3 B\n') == '-1\n'
    assert solve('5\n9 B\n10 C\n9 B\n7 C\n9 A\n') == '25\n'
    assert solve('20\n10 A\n7 A\n10 B\n9 B\n4 C\n8 A\n10 A\n3 A\n10 B\n5 B\n3 B\n8 B\n1 B\n8 A\n2 A\n5 C\n9 A\n6 A\n6 C\n10 A\n') == '7\n'
    assert solve('7\n198 BC\n259 AC\n125 BA\n298 CAB\n252 CA\n98 AC\n284 BAC\n') == '223\n'
    assert solve('6\n193 B\n41 AB\n138 C\n237 BA\n267 ACB\n187 BAC\n') == '179\n'
    assert solve('18\n5 AC\n1 AC\n1 AC\n4 BA\n1 BC\n7 CA\n6 AC\n8 CB\n5 AB\n7 CA\n7 BA\n9 AC\n9 CA\n7 CB\n1 CA\n3 CA\n4 BA\n3 CB\n') == '2\n'
    assert solve('5\n292 BCA\n247 A\n254 CA\n178 CA\n104 B\n') == '282\n'
    assert solve('10\n8 B\n9 A\n1 C\n2 A\n7 B\n9 B\n4 C\n9 A\n9 B\n2 A\n') == '10\n'
    assert solve('2\n9 AB\n4 BC\n') == '13\n'
    assert solve('5\n9 CA\n5 CB\n3 AB\n9 CA\n5 CB\n') == '8\n'
    assert solve('10\n8 CA\n1 AB\n1 CA\n7 CA\n8 BC\n3 CA\n9 AC\n7 CA\n7 AB\n6 AC\n') == '2\n'
    assert solve('20\n10 CA\n1 CB\n10 BC\n4 AC\n4 BA\n6 CB\n10 CB\n8 BC\n9 BC\n1 BA\n10 AB\n9 AB\n9 BA\n5 BA\n6 CA\n10 BA\n2 CA\n7 CA\n6 BA\n7 AC\n') == '2\n'
    assert solve('7\n10 ABC\n4 A\n4 B\n3 C\n5 AB\n4 BC\n3 AB\n') == '6\n'
    assert solve('25\n8 CA\n4 AB\n8 CA\n4 CA\n7 CB\n4 CB\n4 CB\n2 AC\n2 CA\n3 BC\n4 AC\n7 AB\n3 CA\n5 BC\n7 CB\n9 CA\n7 AB\n7 CA\n9 BA\n8 AC\n6 BA\n2 AC\n1 CB\n5 AB\n3 AB\n') == '3\n'
    assert solve('8\n99 CA\n256 CA\n276 BCA\n253 B\n269 CB\n241 CB\n249 CBA\n109 B\n') == '208\n'
    print('OK')

if __name__ == '__main__':
    main()
