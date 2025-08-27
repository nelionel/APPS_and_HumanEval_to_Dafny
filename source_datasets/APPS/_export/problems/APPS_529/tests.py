import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('AprilFool\n14\n') == 'AprILFooL\n'
    assert solve('abcdefabc\n3\n') == 'ABCdefABC\n'
    assert solve('fgWjSAlPOvcAbCdDEFjz\n7\n') == 'FGwjsAlpovCABCDDEFjz\n'
    assert solve('sm\n26\n') == 'SM\n'
    assert solve('GnlFOqPeZtPiBkvvLhaDvGPgFqBTnLgMT\n12\n') == 'GnLFoqpEztpIBKvvLHADvGpGFqBtnLGmt\n'
    assert solve('sPWSFWWqZBPon\n3\n') == 'spwsfwwqzBpon\n'
    assert solve('fQHHXCdeaintxHWcFcaSGWFvqnYMEByMlSNKumiFgnJB\n0\n') == 'fqhhxcdeaintxhwcfcasgwfvqnymebymlsnkumifgnjb\n'
    assert solve('RtsUOGkraqKyjTktAXloOEmQj\n18\n') == 'RtsuOGKRAQKyJtKtAxLOOEMQJ\n'
    assert solve('DuFhhnq\n4\n') == 'Dufhhnq\n'
    assert solve('RvpuYTxsbDiJDOLauRlfatcfwvtnDzKyaewGrZ\n22\n') == 'RVPUyTxSBDIJDOLAURLFATCFwVTNDzKyAEwGRz\n'
    assert solve('isfvbcBEEPaXUDhbVhwddjEutVQqNdlimIKjUnajDQ\n2\n') == 'isfvBcBeepAxudhBvhwddjeutvqqndlimikjunAjdq\n'
    assert solve('VtQISIHREYaEGPustEkzJRN\n20\n') == 'vTQISIHREyAEGPuSTEKzJRN\n'
    assert solve('jWBVk\n17\n') == 'JwBvK\n'
    assert solve('VWOibsVSFkxPCmyZLWIOxFbfXdlsNzxVcUVf\n8\n') == 'vwoiBsvsFkxpCmyzlwioxFBFxDlsnzxvCuvF\n'
    assert solve('HXyXuYceFtVUMyLqi\n21\n') == 'HxyxUyCEFTvUMyLQI\n'
    assert solve('tAjlldiqGZUayJZHFQHFJVRukaIKepPVucrkyPtMrhIXoxZbw\n12\n') == 'tAJLLDIqGzuAyJzHFqHFJvruKAIKEppvuCrKyptmrHIxoxzBw\n'
    assert solve('fBUycJpfGhsfIVnXAovyoDyndkhv\n9\n') == 'FBuyCjpFGHsFIvnxAovyoDynDkHv\n'
    assert solve('uehLuNwrjO\n0\n') == 'uehlunwrjo\n'
    assert solve('gfSAltDEjuPqEsOFuiTpcUpCOiENCLbHHnCgvCQtW\n13\n') == 'GFsALtDEJupqEsoFuItpCupCoIEnCLBHHnCGvCqtw\n'
    assert solve('SICNEaKsjCnvOEcVqFHLIC\n16\n') == 'sICNEAKsJCNvOECvqFHLIC\n'
    print('OK')

if __name__ == '__main__':
    main()
