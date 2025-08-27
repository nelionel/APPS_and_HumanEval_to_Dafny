import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 5\n') == '2\n4 5\n'
    assert solve('4 3\n') == '3\n2 3 1\n'
    assert solve('5 1\n') == '-1\n'
    assert solve('1 100000\n') == '1\n99999\n'
    assert solve('96024 12472\n') == '-1\n'
    assert solve('21741 3575\n') == '-1\n'
    assert solve('58934 6404\n') == '-1\n'
    assert solve('89829 8298\n') == '-1\n'
    assert solve('5499 1023\n') == '-1\n'
    assert solve('247 3270\n') == '62\n3228 3223 3212 3243 3230 3241 3263 3227 3255 3265 3262 3239 3261 3235 3219 3236 3231 3267 3210 3233 3258 3266 3237 3232 3252 3218 3251 3222 3242 3216 3256 3238 3253 3247 3214 3259 3217 3211 3269 3215 3220 3246 3221 3225 3264 3244 3250 3257 3209 3248 3234 3268 3260 3229 3254 3270 3245 3226 3213 3240 3249 3224\n'
    assert solve('58413 1253\n') == '-1\n'
    assert solve('100000 1\n') == '-1\n'
    assert solve('1 1\n') == '1\n1\n'
    assert solve('100000 14047\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
