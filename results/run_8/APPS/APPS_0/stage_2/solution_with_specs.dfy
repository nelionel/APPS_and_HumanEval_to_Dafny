method solve(s: string) returns (result: int)
    requires |s| >= 1
    requires |s| <= 500000
    requires forall i :: 0 <= i < |s| ==> s[i] in "abcdefghijklmnopqrstuvwxyz[]:|"
    ensures result == -1 || result >= 4
    ensures result != -1 ==> (
        exists ind, bind :: 0 <= ind < bind < |s| &&
        // ind is the first ':' that has a '[' before it
        s[ind] == ':' &&
        (exists j :: 0 <= j <= ind && s[j] == '[') &&
        (forall k :: 0 <= k < ind && s[k] == ':' ==> !(exists j :: 0 <= j <= k && s[j] == '[')) &&
        // bind is the last ':' that has a ']' after it  
        s[bind] == ':' &&
        (exists k :: bind <= k < |s| && s[k] == ']') &&
        (forall k :: bind < k < |s| && s[k] == ':' ==> !(exists j :: k <= j < |s| && s[j] == ']')) &&
        result == 4 + |set i | ind < i < bind && s[i] == '|'|
    )
    ensures result == -1 ==> (
        // No valid accordion can be formed
        !(exists ind, bind :: 0 <= ind < bind < |s| && 
          s[ind] == ':' && s[bind] == ':' &&
          (exists j :: 0 <= j <= ind && s[j] == '[') &&
          (forall k :: 0 <= k < ind && s[k] == ':' ==> !(exists j :: 0 <= j <= k && s[j] == '[')) &&
          (exists k :: bind <= k < |s| && s[k] == ']') &&
          (forall k :: bind < k < |s| && s[k] == ':' ==> !(exists j :: k <= j < |s| && s[j] == ']'))
        )
    )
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
    
    if ind == -1 || bind == -1 || ind >= bin