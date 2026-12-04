% Prolog program to find the sum of integers from 1 to N.

sum_n(0, 0).
sum_n(N, Sum) :-
    N > 0,
    N1 is N - 1,
    sum_n(N1, S1),
    Sum is N + S1.

% Example query:
% ?- sum_n(5, S).
% Output: S = 15.
