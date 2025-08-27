import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4 9 0\n') == '5.00000000000000000000\n'
    assert solve('3 4 10 40\n') == '4.56425719433005567605\n'
    assert solve('1 1 2 11\n') == '0.00872661856949313926\n'
    assert solve('1000 1000 2 11\n') == '8.72661856949313604736\n'
    assert solve('1000 1000 6 1\n') == '1997.69677296990135817456\n'
    assert solve('114 514 6 0\n') == '628.00000000000000000000\n'
    assert solve('364 364 2 0\n') == '364.00000000000000000000\n'
    assert solve('889 464 0 0\n') == '425.00000000000000000000\n'
    assert solve('889 464 0 1\n') == '429.44510652313227103138\n'
    assert solve('911 311 0 30\n') == '1214.07419133267561284217\n'
    assert solve('249 677 2 24\n') == '645.09391286421543459939\n'
    assert solve('310 941 4 28\n') == '705.62305760224245665402\n'
    assert solve('243 290 9 36\n') == '315.58856888803008422517\n'
    assert solve('858 203 11 21\n') == '1031.72462874262234588940\n'
    assert solve('219 852 8 46\n') == '640.51032521240831152376\n'
    assert solve('944 305 10 32\n') == '1142.87647693641628066086\n'
    assert solve('445 501 5 8\n') == '756.26049783473536042289\n'
    assert solve('918 368 6 42\n') == '743.60536336685968306082\n'
    assert solve('550 58 0 20\n') == '572.43766922187926993182\n'
    assert solve('920 200 7 50\n') == '854.91314159943909911643\n'
    print('OK')

if __name__ == '__main__':
    main()
