from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.userInput import User_input
from model.predict import predict_sentiment as run_sentiment_prediction

app=FastAPI()

@app.get('/')
def home_page():
    return {"message":'Sentiment_analysis model'}


@app.post('/predict')
def predict(data: User_input):
    try:
        prediction = run_sentiment_prediction(data.tweet)
        return JSONResponse(status_code=200, content={"prediction": prediction})
    except Exception as error:
        return JSONResponse(status_code=500, content={"detail": str(error)})

