import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('RYBGRYBGR\n') == '0 0 0 0'
    assert solve('!RGYB\n') == '0 1 0 0'
    assert solve('!!!!YGRB\n') == '1 1 1 1'
    assert solve('!GB!RG!Y!\n') == '2 1 1 0'
    assert solve('RYBG\n') == '0 0 0 0'
    assert solve('!Y!!!Y!!G!!!G!!B!!R!!!!B!!!!!Y!!G!R!!!!!!!!!!!!B!!!!GY!B!!!!!YR!G!!!!!!B!Y!B!!!!!!R!G!!!!!!!G!R!!!!B\n') == '20 18 19 18'
    assert solve('!R!GBRYG!RYGB!!G!!YG!!Y!!\n') == '3 5 2 1'
    assert solve('RBGYRBGYRBGYRBGYRBGYRBGYRBGYRBGYRBGYRBGYRBGYRBGYRBGYRBGYRBGYRBGYRBGYRBGYRBGYRBGYRBGYRBGYRBGYRBGYRBGY\n') == '0 0 0 0'
    assert solve('GYRB!\n') == '0 0 0 1'
    assert solve('RBYGR\n') == '0 0 0 0'
    assert solve('BRYGB\n') == '0 0 0 0'
    assert solve('YRGBY\n') == '0 0 0 0'
    assert solve('GBYRG\n') == '0 0 0 0'
    assert solve('GBYR!!!!\n') == '1 1 1 1'
    assert solve('!!!BRYG!!\n') == '2 1 1 1'
    assert solve('!!!YBGR!!!\n') == '1 2 1 2'
    assert solve('R!!Y!!B!!G!\n') == '2 2 1 2'
    assert solve('!!!!BR!!!!GY\n') == '2 2 2 2'
    assert solve('!!!!!!!!!!!!!!!!!!Y!!!!!!!!!!!!!!!!!!B!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!G!!R!!!!!!!!!!!!\n') == '24 24 24 24'
    assert solve('!!G!!!G!!!G!!!G!!!GB!!G!!!G!!YG!!!G!!!G!!!G!!!G!!!G!!!G!!!G!!!G!!!G!!!G!!!G!!!G!!!G!!!G!!!G!R!G!!!G!\n') == '24 24 24 0'
    print('OK')

if __name__ == '__main__':
    main()
