from fastapi import FastAPI, HTTPException
from utils.config import APP_NAME,VERSION, lightGBM_Model, XGB_Best_Model, preprocessor
from utils.inference import make_prediction
from utils.request import CustomerData
app = FastAPI(title="Fraud Detection API", version='1.0.0')

@app.get('/',tags=["Healthy"],description="Healthy Check of API")
async def root():
    return{
        'app_name': APP_NAME,
        'version': VERSION,
        "status": "Up & running"
    }

@app.post('/Predict/lightGBM',tags=["Models"],description="Predict Using lightGBM")
async def prediction(data:CustomerData):
  try:
     result = make_prediction(data=data,model=lightGBM_Model,pipline=preprocessor)
     return result
  except HTTPException as e:
     raise HTTPException(status_code=500, 
                         detail=f'There is an error in prediction using LighGBM, {str(e)}')
  

@app.post('/Predict/XGBoost',tags=["Models"], description="Predict Using XGBoost")
async def predict_XGBoost(data:CustomerData):
     try:
        result = make_prediction(model=XGB_Best_Model,pipline=preprocessor,data=data)
        return result
     except HTTPException as e:
        raise HTTPException(status_code=500, 
                            detail=f'There is an error in prediction using XGBoost, {str(e)}')
  