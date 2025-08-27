import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('RRU\n') == '-1\n'
    assert solve('UDUR\n') == '1\n'
    assert solve('RUUR\n') == '2\n'
    assert solve('DDDD\n') == '2\n'
    assert solve('RRRR\n') == '2\n'
    assert solve('RRRUUD\n') == '2\n'
    assert solve('UDURLRDURLRD\n') == '1\n'
    assert solve('RLRU\n') == '1\n'
    assert solve('RDDLLDLUUUDDRDRURLUUURLLDDLRLUURRLLRRLDRLLUDRLRULLDLRRLRLRLRUDUUDLULURLLDUURULURLLRRRURRRDRUUDLDRLRDRLRRDDLDLDLLUDRUDRLLLLDRDUULRUURRDLULLULDUDULRURRDDDLLUDRLUDDLDDDRRDDDULLLLDLDRLRRLRRDDRLULURRUDRDUUUULDURUDRDLDDUDUDRRURDULRRUDRLRRDLUURURDLDRLRDUDDDLDDDURURLUULRDUUULRURUDUDRRUDULLLUUUDRLLDRRDDLRUDRDRDLLRURURRRULURURRRLUUULRRRUURUUDURUDDLLDLDRLRDLDRLLDLDRDRRLRRRURUUUDRDLRLRUDRLULUUULUDDLULDLRLLRDUULLRLRURLRURULLLUDUDDLRULRDUURURLDLUURRRDURRLLDRUUDRDLLDUUDLURUDDUUUULRLLURLUDDRLRRDRURLRUDRLDDRLLL\n') == '-1\n'
    assert solve('LDLDLDLDLDRULD\n') == '5\n'
    assert solve('LULULURULLLU\n') == '5\n'
    assert solve('DRDRDDRR\n') == '4\n'
    assert solve('LR\n') == '0\n'
    assert solve('UL\n') == '1\n'
    assert solve('UD\n') == '0\n'
    assert solve('R\n') == '-1\n'
    assert solve('LU\n') == '1\n'
    assert solve('RR\n') == '1\n'
    assert solve('UDLR\n') == '0\n'
    assert solve('RRRRRLLUUUUDD\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
