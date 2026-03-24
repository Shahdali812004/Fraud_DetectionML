import os
from dotenv import load_dotenv
import joblib
# To read .env variables and make directries

#Load .env file
load_dotenv(override=True)

#Variables
APP_NAME = os.getenv('APP_NAME')
VERSION = os.getenv('VERSION')
API_SECRET_KEY = os.getenv('API_SECRET_KEY')


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARTIFACTS_FOLDER_PATH = os.path.join(BASE_DIR, 'Artifacts')

#Load Models
preprocessor = joblib.load(os.path.join(ARTIFACTS_FOLDER_PATH, 'Preprocessor.pkl'))
lightGBM_Model = joblib.load(os.path.join(ARTIFACTS_FOLDER_PATH, 'LightGBM_model.pkl'))
XGB_Best_Model = joblib.load(os.path.join(ARTIFACTS_FOLDER_PATH, 'XGB_best_model.pkl'))