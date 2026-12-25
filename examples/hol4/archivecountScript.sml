Theory archivecount
Ancestors
  list arithmetic

(* Count the approved records in a batch; T means approved. *)
Definition approved_count_def:
  approved_count (batch : bool list) = LENGTH (FILTER (\b. b) batch)
End

(* Partitioning a batch never changes the total over its pieces. *)
Theorem approved_count_append:
  !front back.
    approved_count (front ++ back) =
    approved_count front + approved_count back
Proof
  simp [approved_count_def, FILTER_APPEND_DISTRIB, LENGTH_APPEND]
QED

(* A separate concrete proof checks the intended policy on mixed data. *)
Theorem approved_count_sample:
  approved_count ([T; F; F] ++ [F; T]) = 2
Proof
  EVAL_TAC
QED
