# Mathematical formalism

Let B be the nominal cost, m applicable multipliers, p fixed penalties, S_k the balance and Q_k the allocation for period k.

Base adjusted cost: `C = B * product(m) + sum(p)`.

Effective cost: `E = C + sum_k(tau_k * max(0, C - max(0, S_k)))`.

Debit each balance: `S_k = S_k - E`.

Renewal: `S_k = Q_k + min(0, S_k)`.

Rebate b: `S_k = min(Q_k, S_k + b)`.

Overdraft charges are computed independently from C, without cascading. Existing debt does not compound. ORP applies whenever any balance is negative.

Example: C=40, balances (12,45,1800), reference rates (0.25,0.5,1). E=47; resulting balances (-35,-2,1753).
