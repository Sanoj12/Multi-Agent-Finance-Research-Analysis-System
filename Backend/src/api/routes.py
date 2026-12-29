
import numpy as np
import pandas as pd
import math

from fastapi import APIRouter
from pydantic import BaseModel

from src.graph.workflow import graph

router = APIRouter()


class AnalysisRequest(BaseModel):
    user_query: str
    ticker: str





def clean_data(data):

    if isinstance(data, dict):
        return {
            str(key): clean_data(value)
            for key, value in data.items()
        }

    if isinstance(data, (list, tuple)):
        return [clean_data(value) for value in data]

    if isinstance(data, np.generic):
        return clean_data(data.item())

    if isinstance(data, np.ndarray):
        return clean_data(data.tolist())

    if isinstance(data, pd.DataFrame):
        return clean_data(data.to_dict())

    if isinstance(data, pd.Series):
        return clean_data(data.to_dict())

    if isinstance(data, float):
        if math.isnan(data) or math.isinf(data):
            return None

    if isinstance(data, pd.Timestamp):
        return data.isoformat()

    return data


@router.post("/analyze")
def analyze_company(request: AnalysisRequest):

    ticker = request.ticker.strip().upper()

    initial_state = {
        "user_query": request.user_query,
        "ticker": ticker,
        "route": None,
        "fundamental_data": None,
        "technical_data": None,
        "report": None
    }

    # Execute LangGraph
    result = graph.invoke(initial_state)

    # Convert NumPy values into JSON-compatible values
    result = clean_data(result)

    return {
        "success": True,
        "data": result
    }
