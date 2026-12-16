from fastapi import FastAPI
app=FastAPI(title='uranus-agent')
@app.get('/api/health')
def h(): return {'status':'ok','node':'uranus-agent'}
