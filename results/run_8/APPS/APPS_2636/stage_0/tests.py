import importlib

def get_func():
    mod = importlib.import_module('solution')
    fn_name = 'getSkyline'
    if hasattr(mod, fn_name):
        return getattr(mod, fn_name)
    if hasattr(mod, 'Solution'):
        obj = mod.Solution()
        if hasattr(obj, fn_name):
            return getattr(obj, fn_name)
    raise AttributeError(f'Function {fn_name} not found in solution module')

def main():
    fn = get_func()
    assert fn([[2, 9, 10], [3, 7, 15], [5, 12, 12], [15, 20, 10], [19, 24, 8]]) == [[2, 10], [3, 15], [7, 12], [12, 0], [15, 10], [20, 8], [24, 0]]
    assert fn([[0, 2, 3], [2, 5, 3]]) == [[0, 3], [5, 0]]
    print('OK')

if __name__ == '__main__':
    main()
