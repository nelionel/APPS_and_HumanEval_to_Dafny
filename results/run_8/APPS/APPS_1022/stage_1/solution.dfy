method solve(n: int, l: seq<int>, r: seq<int>) returns (result: (bool, seq<int>))
  requires n >= 1
  requires |l| == n
  requires |r| == n
  ensures result.0 ==> |result.1| == n
{
  // Check basic constraints
  var valid := true;
  var s := new int[n];
  
  for i := 0 to n
    invariant valid ==> forall k :: 0 <= k < i ==> l[k] <= k && r[k] <= n - k - 1
  {
    if l[i] > i || r[i] > n - i - 1 {
      valid := false;
      break;
    }
    s[i] := n - l[i] - r[i];
  }
  
  if !valid {
    return (false, []);
  }
  
  // Verify the solution
  for i := 0 to n
    invariant valid ==> forall k :: 0 <= k < i ==> countLeft(s[..], k, s[k]) == l[k] && countRight(s[..], k, s[k]) == r[k]
  {
    var leftCount := countLeft(s[..], i, s[i]);
    var rightCount := countRight(s[..], i, s[i]);
    
    if leftCount != l[i] || rightCount != r[i] {
      valid := false;
      break;
    }
  }
  
  if valid {
    return (true, s[..]);
  } else {
    return (false, []);
  }
}

function countLeft(arr: seq<int>, pos: int, value: int): int
  requires 0 <= pos < |arr|
{
  if pos == 0 then 0
  else
    (if arr[pos-1] > value then 1 else 0) + countLeft(arr, pos-1, value)
}

function countRight(arr: seq<int>, pos: int, value: int): int
  requires 0 <= pos < |arr|
{
  countRightHelper(arr, pos+1, |arr|, value)
}

function countRightHelper(arr: seq<int>, start: int, end: int, value: int): int
  requires 0 <= start <= end <= |arr|
{
  if start >= end then 0
  else
    (if arr[start] > value then 1 else 0) + countRightHelper(arr, start+1, end, value)
}