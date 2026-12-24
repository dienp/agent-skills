# Additional damage check · after the second game

The fixed-time hit in the original browser suite failed on game 2. A replay of seed 7241 showed it attempted an ordinary hit 0.117 seconds after a real hit from an enemy, with 0.943 seconds of protection remaining. The test required losing a heart. The brief requires temporary protection.

Preserve the failed check. Add a separate check on all nine games. Record the starting state of the original test and confirm that the same condition still gives the same raw result. From a separate fresh start on 7241 and 7711, wait for vulnerability, apply an ordinary hit, repeat immediately and after 150 ms, wait for expiry and try again. Check that the first and final hits remove a heart and the two in between do not. Never overwrite or increase the recorded 40-check score. An already protected start followed by correct behavior from vulnerability does not warrant changing the game to fit the check.

A separate stationary replay for the second game checks the actual tuning request, counting enemy presence over 24 steps of one second and applying the first choice whenever offered. This, the first game's balance replay and the immunity trace are follow-up diagnostics. Changing enemy density is not automatically an improvement.
