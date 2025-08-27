method solve(s: string) returns (result: int)
{
    var n := |s|;
    
    // Find first colon after first opening bracket
    var ind := -1;
    var f := false;
    var i := 0;
    while i < n {
        if s[i] == '[' {
            f := true;
        } else if s[i] == ':' {
            if f {
                ind := i;
                break;
            }
        }
        i := i + 1;
    }
    
    // Find last colon before last closing bracket
    var bind := -1;
    f := false;
    i := n - 1;
    while i >= 0 {
        if s[i] == ']' {
            f := true;
        } else if s[i] == ':' {
            if f {
                bind := i;
                break;
            }
        }
        i := i - 1;
    }
    
    if ind == -1 || bind == -1 || ind >= bind {
        result := -1;
    } else {
        var ans := 4;
        i := ind + 1;
        while i < bind {
            if s[i] == '|' {
                ans := ans + 1;
            }
            i := i + 1;
        }
        result := ans;
    }
}