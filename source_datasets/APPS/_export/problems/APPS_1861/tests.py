import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\nSET\nETS\nTSE\n') == '1'
    assert solve('3 4\nSETE\nETSE\nTSES\n') == '0'
    assert solve('5 4\nSETT\nTEST\nEEET\nESTE\nSTES\n') == '2'
    assert solve('2 2\nES\nTE\n') == '0'
    assert solve('1 1\nT\n') == '0'
    assert solve('3 1\nE\nS\nT\n') == '1'
    assert solve('10 3\nTSS\nSEE\nESS\nSES\nSTS\nTET\nTEE\nSSE\nETS\nTSE\n') == '2'
    assert solve('10 3\nTSS\nSEE\nESS\nSES\nSTS\nTET\nEES\nEEE\nTTS\nTSE\n') == '5'
    assert solve('24 4\nSETS\nETES\nSSST\nESTE\nTSES\nSSES\nTESS\nSEEE\nETEE\nETSS\nSSEE\nESTT\nSTSS\nTTTT\nTEEE\nTSEE\nESET\nTTTE\nETTT\nSTEE\nSTTE\nESSS\nTEET\nTETE\n') == '31'
    assert solve('5 2\nTT\nEE\nTE\nET\nES\n') == '1'
    print('OK')

if __name__ == '__main__':
    main()
