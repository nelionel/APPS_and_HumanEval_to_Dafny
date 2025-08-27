method isPalindrome(s: string) returns (result: bool)
{
    var n := |s|;
    result := true;
    var i := 0;
    while i < n / 2 && result
    {
        if s[i] != s[n - 1 - i] {
            result := false;
        }
        i := i + 1;
    }
}

method solve(s: string, k: int) returns (result: string)
{
    if |s| % k != 0 {
        result := "NO";
        return;
    }
    
    var step := |s| / k;
    var i := 0;
    while i < k
    {
        var substring := s[i * step .. (i + 1) * step];
        var isPali := isPalindrome(substring);
        if !isPali {
            result := "NO";
            return;
        }
        i := i + 1;
    }
    
    result := "YES";
}