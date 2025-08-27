import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('aba,123;1a;0\n') == '"123,0"\n"aba,1a"\n'
    assert solve('1;;01,a0,\n') == '"1"\n",01,a0,"\n'
    assert solve('1\n') == '"1"\n-\n'
    assert solve('a\n') == '-\n"a"\n'
    assert solve(',;,,;\n') == '-\n",,,,,"\n'
    assert solve('123;abacab,123;1,sadasfas,123213132g;02131313;aaa,0,012;0;03242;1\n') == '"123,123,1,0,0,1"\n"abacab,sadasfas,123213132g,02131313,aaa,012,03242"\n'
    assert solve('.\n') == '-\n"."\n'
    assert solve(';\n') == '-\n","\n'
    assert solve('6;2,\n') == '"6,2"\n""\n'
    assert solve('000\n') == '-\n"000"\n'
    assert solve('5345rhhr34t.k;k;k;k;k;5677;000000,000000;000098,0.70k;89.;;;\n') == '"5677"\n"5345rhhr34t.k,k,k,k,k,000000,000000,000098,0.70k,89.,,,"\n'
    assert solve('100.000\n') == '-\n"100.000"\n'
    assert solve(',,;,;,5345rh;hr;34t.k;k;k0,;,0,;k;k;5677.;000000,000000;000098,000.70k;89.;;;\n') == '"0"\n",,,,,,5345rh,hr,34t.k,k,k0,,,,k,k,5677.,000000,000000,000098,000.70k,89.,,,"\n'
    assert solve('01\n') == '-\n"01"\n'
    assert solve('ashasg,00000,00,;,hahaha,kheng\n') == '-\n"ashasg,00000,00,,,hahaha,kheng"\n'
    assert solve('00,0.0;00;0;,,0,0.0.0,,000,010;;\n') == '"0,0"\n"00,0.0,00,,,0.0.0,,000,010,,"\n'
    assert solve(',2\n') == '"2"\n""\n'
    assert solve('123.123232,123.,.123,..,231.;0.,,.0;;123;123.1;.a\n') == '"123"\n"123.123232,123.,.123,..,231.,0.,,.0,,123.1,.a"\n'
    assert solve('123456789\n') == '"123456789"\n-\n'
    assert solve('00\n') == '-\n"00"\n'
    print('OK')

if __name__ == '__main__':
    main()
