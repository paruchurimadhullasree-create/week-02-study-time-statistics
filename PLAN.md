# Implementation Plan

1. Inputs: reproduce the exact Sheet 3 examples; use eight synthetic study-hour values and eight paired synthetic quiz marks for the independent task.
2. Expected outputs: summary statistics, population/sample variance and standard deviation, dot product, covariance/correlation, outlier comparison, constant-vector handling, gradient-descent loss histories and a plot.
3. Order: create the virtual environment; install NumPy and Matplotlib; run the original walkthrough scripts unchanged; save their output; run the independent statistics; run the gradient-descent comparison; inspect outputs and test report.
4. Dependencies: Python standard library, NumPy and Matplotlib only. No external data download is required.
5. Validation: hand-check the mean (22.5/8 = 2.8125), population variance (12.46875/8 = 1.55859375), and first gradient step (gradient = -28/3; at rate 0.01, new weight = 0.093333...).
