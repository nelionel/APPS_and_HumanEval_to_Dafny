import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('z\n') == '3\n'
    assert solve('V_V\n') == '9\n'
    assert solve('Codeforces\n') == '130653412\n'
    assert solve('zHsIINYjVtU71kmM9E\n') == '130312847\n'
    assert solve('fRRNAdMvLFTX21T0FG5gyn7NG0SaIvzGG_g_SO\n') == '547121709\n'
    assert solve('Lb1T3sA4BcTx4KAgLIsl-dNOGDvimpxZOxJfMz6VC3nQkB3Y780qqX_1dnjjb59H9X\n') == '680590434\n'
    assert solve('2kdYy5-G2-TL5dtLRKcp0ScPGQMrEjwsXuxJHZb4EOd7g7NSQYiAuX2O40PKVyMGEQ1WzW6TvQqbrM1O6e3TdduRsk\n') == '39961202\n'
    assert solve('kuCerLoRuMSm6wa_YM\n') == '172815616\n'
    assert solve('_\n') == '1\n'
    assert solve('0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_\n') == '803556829\n'
    assert solve('0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_\n') == '188799173\n'
    assert solve('__________\n') == '1\n'
    assert solve('___________________________________________________________________X________________________________\n') == '81\n'
    assert solve('Bq\n') == '729\n'
    assert solve('UhXl\n') == '19683\n'
    assert solve('oXyg5\n') == '43046721\n'
    assert solve('6\n') == '81\n'
    print('OK')

if __name__ == '__main__':
    main()
