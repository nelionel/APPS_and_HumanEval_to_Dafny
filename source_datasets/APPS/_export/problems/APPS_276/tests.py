import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\nred\npurple\nyellow\norange\n') == '2\nTime\nSpace\n'
    assert solve('0\n') == '6\nReality\nTime\nMind\nSpace\nPower\nSoul\n'
    assert solve('6\npurple\nblue\nyellow\nred\ngreen\norange\n') == '0\n'
    assert solve('1\npurple\n') == '5\nMind\nSpace\nReality\nSoul\nTime\n'
    assert solve('3\nblue\norange\npurple\n') == '3\nReality\nMind\nTime\n'
    assert solve('2\nyellow\nred\n') == '4\nTime\nPower\nSoul\nSpace\n'
    assert solve('1\ngreen\n') == '5\nReality\nSpace\nMind\nPower\nSoul\n'
    assert solve('2\npurple\ngreen\n') == '4\nSpace\nReality\nSoul\nMind\n'
    assert solve('1\nblue\n') == '5\nMind\nSoul\nTime\nPower\nReality\n'
    assert solve('2\npurple\nblue\n') == '4\nReality\nTime\nSoul\nMind\n'
    assert solve('2\ngreen\nblue\n') == '4\nPower\nMind\nSoul\nReality\n'
    assert solve('3\npurple\ngreen\nblue\n') == '3\nSoul\nReality\nMind\n'
    assert solve('1\norange\n') == '5\nReality\nTime\nSpace\nMind\nPower\n'
    assert solve('2\npurple\norange\n') == '4\nTime\nSpace\nReality\nMind\n'
    assert solve('2\norange\ngreen\n') == '4\nMind\nReality\nSpace\nPower\n'
    assert solve('3\norange\npurple\ngreen\n') == '3\nReality\nSpace\nMind\n'
    assert solve('2\norange\nblue\n') == '4\nPower\nReality\nMind\nTime\n'
    assert solve('3\nblue\ngreen\norange\n') == '3\nMind\nReality\nPower\n'
    assert solve('4\nblue\norange\ngreen\npurple\n') == '2\nMind\nReality\n'
    assert solve('1\nred\n') == '5\nSoul\nTime\nPower\nMind\nSpace\n'
    print('OK')

if __name__ == '__main__':
    main()
