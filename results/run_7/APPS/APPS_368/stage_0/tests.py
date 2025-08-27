import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('...QK...\n........\n........\n........\n........\n........\n........\n...rk...\n') == 'White\n'
    assert solve('rnbqkbnr\npppppppp\n........\n........\n........\n........\nPPPPPPPP\nRNBQKBNR\n') == 'Draw\n'
    assert solve('rppppppr\n...k....\n........\n........\n........\n........\nK...Q...\n........\n') == 'Black\n'
    assert solve('....bQ.K\n.B......\n.....P..\n........\n........\n........\n...N.P..\n.....R..\n') == 'White\n'
    assert solve('b....p..\nR.......\n.pP...b.\npp......\nq.PPNpPR\n..K..rNn\nP.....p.\n...Q..B.\n') == 'White\n'
    assert solve('...Nn...\n........\n........\n........\n.R....b.\n........\n........\n......p.\n') == 'White\n'
    assert solve('...p..Kn\n.....Pq.\n.R.rN...\n...b.PPr\np....p.P\n...B....\np.b.....\n..N.....\n') == 'Black\n'
    assert solve('q.......\nPPPPPPPP\n........\n........\n........\n........\n........\n........\n') == 'Black\n'
    assert solve('q.......\nPPPPPPPP\nP.......\n........\n........\n........\n........\n........\n') == 'Draw\n'
    assert solve('q.......\nPPPPPPPP\nPP......\n........\n........\n........\n........\n........\n') == 'White\n'
    assert solve('r.......\nPPPP....\n........\n........\n........\n........\n........\n........\n') == 'Black\n'
    assert solve('r.......\nPPPPP...\n........\n........\n........\n........\n........\n........\n') == 'Draw\n'
    assert solve('r.......\nPPPPPP..\n........\n........\n........\n........\n........\n........\n') == 'White\n'
    assert solve('b.......\nPP......\n........\n........\n........\n........\n........\n........\n') == 'Black\n'
    assert solve('b.......\nPPP.....\n........\n........\n........\n........\n........\n........\n') == 'Draw\n'
    assert solve('b.......\nPPPP....\n........\n........\n........\n........\n........\n........\n') == 'White\n'
    assert solve('n.......\nPP......\n........\n........\n........\n........\n........\n........\n') == 'Black\n'
    assert solve('n.......\nPPP.....\n........\n........\n........\n........\n........\n........\n') == 'Draw\n'
    assert solve('n.......\nPPPP....\n........\n........\n........\n........\n........\n........\n') == 'White\n'
    assert solve('Q.......\npppppppp\n........\n........\n........\n........\n........\n........\n') == 'White\n'
    print('OK')

if __name__ == '__main__':
    main()
