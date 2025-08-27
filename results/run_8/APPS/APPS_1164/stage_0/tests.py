import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('chipsy48.32televizor12.390\n') == '12.438.32\n'
    assert solve('a1b2c3.38\n') == '6.38\n'
    assert solve('aa0.01t0.03\n') == '0.04\n'
    assert solve('test0.50test0.50\n') == '1'
    assert solve('a500b500\n') == '1.000'
    assert solve('tcjbjlbtjf329.910\n') == '329.910'
    assert solve('iwpcfsmzen297.618.42ff585.209.84\n') == '882.828.26\n'
    assert solve('dpinb27.277fwxpdbfg709.917vocemjru16.491ade860.722tvb870.469.51wrpgy565.046gddrwv202.271.28\n') == '3.252.193.79\n'
    assert solve('vayscqiwpc686.919.75bwyudkz759.174kgqq444.563.54feupje806.486.78vojngmlc385.668.02jrkzbsa819.334b32.509wmjg980.332yh894.786hw356.243oiuueu662.016ychbsklfln21.860.87p836.999.94huhiiqlqoc596.917.99\n') == '8.283.810.89\n'
    assert solve('amhppqxei543.370.32o544.196nocwgxticn776.562nm212.195dcftrrg635.773n646.814.94vrfmjjsgoi405.114k821.983.12rb749.955.62jifmdlgs615.101hg42.083.41gdqififg908.729qrrgopyn684.451avcjul727.150s864.068bcd196.732.37jd349.984.25ghn379.763.11dw881.650.19eysthrm790.534.68gilg546.048qs648.876pdudevipn986.325jcwqq376.669.92qp169.861qyjguum254.785.35kcxgl820.940adtenavaj279.104naaxcl531.444.02jh478.042.53\n') == '16.868.306.83\n'
    assert solve('aasf0.01egfr0.50edfasdf0.99rwer999.999.99\n') == '1.000.001.49\n'
    assert solve('a1.01\n') == '1.01\n'
    assert solve('a0.11\n') == '0.11\n'
    assert solve('r0.30q0.10\n') == '0.40\n'
    assert solve('asd0.03sgbgfh0.27\n') == '0.30\n'
    assert solve('sadfa4.44f0.56\n') == '5'
    assert solve('tr999.999.99r0.01\n') == '1.000.000'
    assert solve('f999.999.99fsdf0.01wef1.10dfs2.90\n') == '1.000.004'
    assert solve('a0.01\n') == '0.01\n'
    assert solve('q999.10\n') == '999.10\n'
    print('OK')

if __name__ == '__main__':
    main()
