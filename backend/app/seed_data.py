from app.database import SessionLocal
from app.models import Sale
from datetime import date, timedelta
import random

db = SessionLocal()

products = [
    (1, "Laptop"),
    (2, "Phone"),
    (3, "Tablet"),
    (4, "Headphones"),
]

start_date = date(2025, 10, 1)

for i in range(180):  # 6 months
    current_date = start_date + timedelta(days=i)
    
    for _ in range(random.randint(3, 8)):  # multiple sales per day
        product = random.choice(products)
        
        sale = Sale(
            date=current_date,
            product_id=product[0],
            product_name=product[1],
            revenue=random.randint(1000, 10000),
            quantity=random.randint(1, 5),
            customer_id=random.randint(100, 500)
        )
        
        db.add(sale)

db.commit()
db.close()

print("Richer dummy data inserted!")