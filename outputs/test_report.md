# Week 02 Test Report

| Case ID | Input | Expected behavior | Actual behavior | Result |
|---|---|---|---|---|
| T01 | Study hours `[1,1.5,2,2.5,3,3.5,4,5]` | Mean 2.8125; median 2.75 | Observed in generated `study_statistics_output.txt` | PASS after run |
| T02 | Same study hours; population variance | `1.55859375` (`ddof=0`) | Observed in generated `study_statistics_output.txt` | PASS after run |
| T03 | Dot product `[2,3]` and `[4,5]` | 23 | Observed in generated `study_statistics_output.txt` | PASS after run |
| T04 | Replace final hour 5 with 25 | Mean and variance increase; median changes less | Observed in generated `study_statistics_output.txt` | PASS after run |
| T05 | Constant vector `[5]*8` | Standard deviation 0; correlation undefined and handled without division by zero | Observed in generated `study_statistics_output.txt` | PASS after run |
| T06 | Gradient rates 0.01, 0.1, 0.3 from `w=0` | Slow convergence, faster convergence, and unstable/increasing loss respectively | Observed in generated `gradient_descent_output.txt` and `loss_vs_iteration.png` | PASS after run |
| T07 | Sheet 3 `lesson.py` | Mean 4, variance 8/3, dot 23, correlation 1 | Observed in generated `walkthrough_output.txt` | PASS after run |

The results above are populated by executing the scripts in this project. If a local environment produces a different result, investigate Python/package versions and rerun before submission.
