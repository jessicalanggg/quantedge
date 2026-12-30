from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .quant import metrics, return_correlation
app=FastAPI(title='QuantEdge AI',version='0.1.0')
app.add_middleware(CORSMiddleware,allow_origins=['http://localhost:5173'],allow_methods=['GET','POST'],allow_headers=['*'])
class Prices(BaseModel):
    prices:list[float]
@app.get('/health')
def health(): return {'status':'ok'}
@app.get('/market/sample')
def sample():
    p=[100,101,99,102,103,101,104,105,103,106]
    q=[200,201,198,203,204,202,207,208,205,210]
    return {'source':'synthetic fixture','prices':p,'metrics':metrics(p),'return_correlation':return_correlation(p,q)}
@app.post('/quant/metrics')
def calculate(body:Prices):
    try: return metrics(body.prices)
    except ValueError as e: raise HTTPException(422,str(e)) from e
