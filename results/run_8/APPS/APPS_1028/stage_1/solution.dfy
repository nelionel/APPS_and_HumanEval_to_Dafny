function comb2(x: int): int
  requires x >= 0
{
  if x >= 2 then x * (x - 1) / 2 else 0
}

method solve(n: int, m: int) returns (minFriends: int, maxFriends: int)
  requires 1 <= m <= n
  ensures minFriends >= 0 && maxFriends >= 0
{
  // Calculate minimum: distribute participants as evenly as possible
  var k := n / m;  // base number of participants per team
  var p := n % m;  // number of teams that get one extra participant
  
  // p teams have (k+1) participants, (m-p) teams have k participants
  var tmpCall1 := comb2(k + 1);
  var tmpCall2 := comb2(k);
  minFriends := p * tmpCall1 + (m - p) * tmpCall2;
  
  // Calculate maximum: put n-m+1 participants in one team, 1 in each other team
  var tmpCall3 := comb2(n - m + 1);
  maxFriends := tmpCall3;
}