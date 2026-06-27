from fastapi import FastAPI 
import asyncio
import httpx    

app = FastAPI() 

@app.get("/fetch-market-data")
async def fetch_market_data():
    async with httpx.AsyncClient() as client:
        req1 = client.get("https://jsonplaceholder.typicode.com/posts/1")
        req2 = client.get("https://jsonplaceholder.typicode.com/posts/2")
        req3 = client.get("https://jsonplaceholder.typicode.com/posts/3")

        responses_1, responses_2, responses_3 = await asyncio.gather(req1, req2, req3)
        print("Responses received:responses_1:", responses_1.json())
        print("Responses received:responses_2:", responses_2.json())
        print("Responses received:responses_3:", responses_3.json())
        return {
            "gdp_data": responses_1.json(),
            "inflation_data": responses_2.json(),
            "employment_data": responses_3.json()
        }

 
