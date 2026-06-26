
from src.data_generator import generate_data
from src.preprocessing import preprocess
from src.baseline import rule_based_score
from src.model import AnomalyModel
from src.evaluation import evaluate

def main():
    df = generate_data()
    X, y = preprocess(df)

    baseline = rule_based_score(df)

    model = AnomalyModel().fit(X)
    pred = model.predict(X)

    print("Baseline:", evaluate(y, baseline))
    print("Model:", evaluate(y, pred))

if __name__ == "__main__":
    main()
