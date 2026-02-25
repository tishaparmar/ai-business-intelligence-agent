from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models import Sale
from datetime import datetime
import pandas as pd
from prophet import Prophet
from sklearn.ensemble import IsolationForest

def get_monthly_revenue(db: Session):
    results = (
        db.query(
            func.date_trunc('month', Sale.date).label("month"),
            func.sum(Sale.revenue).label("total_revenue")
        )
        .group_by(func.date_trunc('month', Sale.date))
        .order_by(func.date_trunc('month', Sale.date))
        .all()
    )

    return [
        {
            "month": result.month.strftime("%Y-%m"),
            "total_revenue": float(result.total_revenue)
        }
        for result in results
    ]

def get_top_products(db: Session):
    results = (
        db.query(
            Sale.product_name,
            func.sum(Sale.revenue).label("total_revenue")
        )
        .group_by(Sale.product_name)
        .order_by(func.sum(Sale.revenue).desc())
        .limit(5)
        .all()
    )

    return [
        {
            "product_name": r.product_name,
            "total_revenue": float(r.total_revenue)
        }
        for r in results
    ]

def forecast_revenue(db: Session, periods: int = 30):
    # Step 1: Get daily revenue
    results = (
        db.query(
            Sale.date,
            func.sum(Sale.revenue).label("total_revenue")
        )
        .group_by(Sale.date)
        .order_by(Sale.date)
        .all()
    )

    if not results:
        return {"error": "Not enough data for forecasting"}

    # Step 2: Convert to DataFrame
    df = pd.DataFrame(
        [{"ds": r.date, "y": float(r.total_revenue)} for r in results]
    )

    # Step 3: Train Prophet model
    model = Prophet()
    model.fit(df)

    # Step 4: Create future dates
    future = model.make_future_dataframe(periods=periods)

    # Step 5: Predict
    forecast = model.predict(future)

    # Step 6: Return only future predictions
    future_forecast = forecast.tail(periods)

    return [
        {
            "date": row["ds"].strftime("%Y-%m-%d"),
            "predicted_revenue": round(float(row["yhat"]), 2),
            "lower_bound": round(float(row["yhat_lower"]), 2),
            "upper_bound": round(float(row["yhat_upper"]), 2)
        }
        for _, row in future_forecast.iterrows()
    ]

def get_worst_products(db: Session):
    results = (
        db.query(
            Sale.product_name,
            func.sum(Sale.revenue).label("total_revenue")
        )
        .group_by(Sale.product_name)
        .order_by(func.sum(Sale.revenue))
        .limit(5)
        .all()
    )

    return [
        {
            "product_name": r.product_name,
            "total_revenue": float(r.total_revenue)
        }
        for r in results
    ]

def top_customers(db: Session):
    results = (
        db.query(
            Sale.customer_id,
            func.sum(Sale.revenue).label("total_spent")
        )
        .group_by(Sale.customer_id)
        .order_by(func.sum(Sale.revenue).desc())
        .limit(5)
        .all()
    )

    return [
        {
            "customer_id": r.customer_id,
            "total_spent": float(r.total_spent)
        }
        for r in results
    ]

def detect_anomalies(db: Session):
    results = (
        db.query(Sale.date, func.sum(Sale.revenue).label("revenue"))
        .group_by(Sale.date)
        .order_by(Sale.date)
        .all()
    )

    df = pd.DataFrame(
        [{"date": r.date, "revenue": float(r.revenue)} for r in results]
    )

    model = IsolationForest(contamination=0.05)
    df["anomaly"] = model.fit_predict(df[["revenue"]])

    anomalies = df[df["anomaly"] == -1]

    return anomalies[["date", "revenue"]].to_dict(orient="records")