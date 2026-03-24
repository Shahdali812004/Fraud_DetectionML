import pandas as pd
from .request import CustomerData

def make_prediction(data:CustomerData, pipline, model):
    
    df = pd.DataFrame([data.model_dump()])

    #Preprocessing
    cols_to_drop = ['step','nameDest','nameOrig','newbalanceDest']
    df.drop(columns=cols_to_drop,inplace=True)
    X_Preprocessed = pipline.transform(df)

    #Predict
    y_pred = model.predict(X_Preprocessed)
    y_prob = model.predict_proba(X_Preprocessed)

    return{
        "Fraud_Predection": bool(y_pred[0]),
        "Fraud_Probabilty": round(float(y_prob[0][1]),4)
    }