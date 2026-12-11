# Week 02 – Study-Time Statistics and Gradient Descent

## Purpose and limitations
This beginner-level practical reproduces the Sheet 3 walkthrough and then performs an independent eight-observation study-time experiment. The values are fictional, self-created teaching data. They are useful for practicing calculations, not for making claims about real learners. Correlation describes linear association in this small sample and does not establish causation.

## Data provenance
The eight study-hour values and paired quiz marks are synthetic values created for this assignment; no external dataset or personal learner records were used. The three-observation gradient-descent dataset is also a small, self-created teaching example.

## Contents
- `lesson.py`: exact Sheet 3 NumPy walkthrough.
- `statistics_workshop.py`: exact five-value statistics workshop.
- `learn_one_weight.py`: supplied one-weight gradient-descent walkthrough.
- `study_statistics.py`: independent eight-value statistics, outlier and constant-vector tests.
- `gradient_descent.py`: learning-rate comparison and loss plot.
- `run_all.py`: runs all scripts in sequence.
- `outputs/`: recorded outputs, plot and test report.

## Environment setup
Python 3.11 is a reasonable starting point. From this folder:

### Windows PowerShell
```powershell
python -m venv .venv
.venv\\Scripts\\activate
python -m pip install -r requirements.txt
python run_all.py
```

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python run_all.py
```

Run individual scripts with `python lesson.py`, `python statistics_workshop.py`, `python learn_one_weight.py`, `python study_statistics.py`, or `python gradient_descent.py`.

## Methods and calculation conventions
- Mean is the arithmetic average; median is the middle value after sorting.
- Population variance uses denominator `n` (`ddof=0`); sample variance uses `n-1` (`ddof=1`).
- Standard deviations are square roots of the corresponding variances.
- The dot product is the sum of pairwise products.
- Covariance uses the population convention (`ddof=0`); Pearson correlation is computed with `numpy.corrcoef`.
- Gradient descent minimizes mean squared error for `x=[1,2,3]`, `y=[2,4,6]`, starting weight `w=0`. Each learning rate starts from the same value. The script records loss before each update and plots loss against iteration.

## Expected behavior and observations
The supplied Sheet 3 examples should reproduce their printed calculations. In the independent data, study hours and quiz marks have a strong positive linear association; this does not show that additional study time caused higher marks. Replacing 5 hours with 25 raises the mean and variance much more than the median. The value 25 is not a plausible number of study hours in one day, so it is treated as a deliberate outlier test, not silently removed.

For a constant vector, standard deviation is zero and Pearson correlation is undefined because its denominator would be zero. `study_statistics.py` handles this explicitly and reports `None` rather than producing a misleading numeric coefficient.

For gradient descent, rate 0.01 should converge slowly, 0.1 should converge quickly, and 0.3 is too large for this objective and should show increasing/unstable loss. Compare the actual generated loss plot and output file.

## Outputs
After a successful run, inspect:
- `outputs/study_statistics_output.txt`
- `outputs/gradient_descent_output.txt`
- `outputs/loss_vs_iteration.png`
- `outputs/test_report.md`

## Test report
The test report records expected and actual behavior for exact calculations, the outlier, the constant-vector boundary case and the controlled learning-rate comparison. Floating-point results are compared with tolerances where applicable.
