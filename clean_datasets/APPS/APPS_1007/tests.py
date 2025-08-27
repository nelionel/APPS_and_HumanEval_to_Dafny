import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 100\n') == '33\n'
    assert solve('5 30\n') == '15\n'
    assert solve('42147 412393322\n') == '251637727\n'
    assert solve('77809 868097296\n') == '440411873\n'
    assert solve('5105 443422097\n') == '363192634\n'
    assert solve('75615 376679484\n') == '373089399\n'
    assert solve('22951 23793302\n') == '1898631\n'
    assert solve('12785 993582106\n') == '286204743\n'
    assert solve('60276 428978808\n') == '376477293\n'
    assert solve('84776 104860385\n') == '10209596\n'
    assert solve('41984 653766991\n') == '17823101\n'
    assert solve('100000 1000000000\n') == '495495496\n'
    assert solve('41163 472310076\n') == '207304047\n'
    assert solve('6983 765352180\n') == '586866999\n'
    assert solve('33493 967727004\n') == '305705165\n'
    assert solve('90898 94010922\n') == '65928728\n'
    assert solve('67298 349286579\n') == '156435206\n'
    assert solve('92452 296773064\n') == '229486976\n'
    assert solve('58832 563860457\n') == '16775206\n'
    assert solve('90234 156145441\n') == '44023160\n'
    print('OK')

if __name__ == '__main__':
    main()
