"""Independent Week 2 practical: descriptive statistics and paired observations."""
import numpy as np

study_hours = np.array([1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0], dtype=float)
quiz_marks = np.array([42, 48, 55, 62, 68, 74, 81, 88], dtype=float)
vector_a = np.array([2, 3], dtype=float)
vector_b = np.array([4, 5], dtype=float)

def safe_correlation(a, b):
    """Return None when either input has zero standard deviation."""
    if np.std(a) == 0 or np.std(b) == 0:
        return None
    return float(np.corrcoef(a, b)[0, 1])

def main():
    lines = []
    def record(label, value):
        lines.append(f"{label}: {value}")

    record("Study hours", study_hours.tolist())
    record("Quiz marks", quiz_marks.tolist())
    record("Mean", study_hours.mean())
    record("Median", np.median(study_hours))
    record("Population variance (ddof=0)", study_hours.var(ddof=0))
    record("Sample variance (ddof=1)", study_hours.var(ddof=1))
    record("Population standard deviation", study_hours.std(ddof=0))
    record("Sample standard deviation", study_hours.std(ddof=1))
    record("Dot product [2,3] . [4,5]", np.dot(vector_a, vector_b))
    record("Population covariance", np.cov(study_hours, quiz_marks, ddof=0)[0, 1])
    record("Pearson correlation", safe_correlation(study_hours, quiz_marks))

    outlier = study_hours.copy()
    outlier[-1] = 25.0
    record("Outlier hours", outlier.tolist())
    record("Outlier mean", outlier.mean())
    record("Outlier median", np.median(outlier))
    record("Outlier population variance", outlier.var(ddof=0))

    constant = np.full(8, 5.0)
    record("Constant vector standard deviation", constant.std())
    record("Constant vector correlation with study hours",
           safe_correlation(constant, study_hours))
    record("Constant-vector correlation handling",
           "Undefined (None) because standard deviation is zero.")

    output = "\\n".join(lines) + "\\n"
    print(output, end="")
    from pathlib import Path
    Path("outputs").mkdir(exist_ok=True)
    Path("outputs/study_statistics_output.txt").write_text(output, encoding="utf-8")

if __name__ == "__main__":
    main()
