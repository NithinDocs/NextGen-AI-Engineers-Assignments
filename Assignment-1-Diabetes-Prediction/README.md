# Assignment 1 – Diabetes Prediction using Machine Learning

**Participant:** Nithin Gowtham S

An end-to-end classification pipeline that predicts whether a patient is likely to have diabetes from 8 medical attributes, built with Python and scikit-learn.

**Main file:** [`Diabetes_Prediction_ML.ipynb`](Diabetes_Prediction_ML.ipynb) (saved with all outputs and charts)

| File | Description |
|---|---|
| `Diabetes_Prediction_ML.ipynb` | The complete solution: Parts 1–4 of the assignment |
| `diabetes.csv` | Dataset: 768 patients, 8 features, target `Outcome` |
| `Assignment_1_Brief.txt` | The assignment brief |

## What the notebook covers
| Part | Content |
|---|---|
| 1. Data preparation | Shape, columns, data types, missing values, statistical summary, class balance, distributions and correlations. Impossible zeros (Glucose, BloodPressure, SkinThickness, Insulin, BMI) treated as missing values. Features (X) and target (y) separated. Stratified 80/20 split (614 / 154 rows). Median imputation and standard scaling inside a scikit-learn `Pipeline`, so nothing leaks from the test set |
| 2. Model building | Logistic Regression, and why it suits this problem (binary target, probability output, interpretable coefficients, small dataset) |
| 3. Training and evaluation | Training accuracy, test accuracy, precision, recall, F1-score, confusion matrix, training vs testing comparison, interpretation |
| 4. Performance analysis | ROC-AUC, 5-fold cross-validation, decision-threshold analysis, feature importance, feature-selection check, comparison with Decision Tree and Random Forest, conclusions and business insights |

## Results
| Metric | Result |
|---|---|
| Training accuracy | 79.6% |
| Test accuracy | 70.8% (baseline, always predicting "no diabetes": 64.9%) |
| Test precision / recall / F1 | 0.60 / 0.50 / 0.55 |
| Test ROC-AUC | 0.81 |
| 5-fold cross-validation accuracy | 78.8% ± 1.9% |
| 5-fold cross-validation ROC-AUC | 0.84 ± 0.02 |

**Key findings**
- Glucose is by far the strongest predictor, followed by BMI, pregnancies, family history (pedigree score) and age.
- Cross-validated accuracy matches training accuracy, so the model is not overfitting; the single 154-patient test split is harder than average.
- At the default 0.5 threshold the model catches half of the diabetic patients. Lowering the threshold to about 0.30–0.40 (or using balanced class weights) catches many more, which suits a screening use case.
- Logistic Regression matches or beats Decision Tree and Random Forest here, and is easier to explain to clinicians.

## How to run
Open the notebook in Google Colab or Jupyter, put `diabetes.csv` in the same folder, and run all cells.
