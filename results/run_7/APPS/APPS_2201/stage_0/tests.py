import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 4 4\n3 5\n5 8\n6 3\n8 4\n') == '22\n'
    assert solve('16 5 2\n8 2\n5 1\n') == '-1\n'
    assert solve('400000000 400000000 3\n1 139613\n19426 13509\n246298622 343529\n') == '0\n'
    assert solve('229 123 2\n170 270968\n76 734741\n') == '50519939\n'
    assert solve('153 105 1\n96 83995\n') == '4031760\n'
    assert solve('281 12 23\n178 650197\n129 288456\n34 924882\n43 472160\n207 957083\n103 724815\n167 308008\n135 906958\n74 242828\n229 146026\n85 241042\n22 39127\n62 47524\n113 760274\n156 562141\n10 209057\n50 714473\n201 164128\n97 624021\n120 102709\n147 388268\n219 933977\n190 950684\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
