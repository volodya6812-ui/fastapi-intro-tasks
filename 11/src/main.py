from fastapi import FastAPI, status
from pydantic import BaseModel, ConfigDict, Field


app = FastAPI()

# Временная база данных
product_list = []
product_id_counter = 1

# BEGIN (write your solution here)
class ProductSpecifications(BaseModel):
    size: str
    color: str
    material: str


class Product(BaseModel):
    name: str
    price: float = Field(..., gt=0)
    specifications: ProductSpecifications


@app.post("/product", status_code=status.HTTP_201_CREATED)
def create_product(product: Product):
    global product_id_counter

    product_data = product.model_dump()
    product_data["id"] = product_id_counter

    product_list.append(product_data)
    product_id_counter += 1

    return {
        "message": "Product added successfully",
        "product": product_data,
    }


@app.get("/products")
def get_products():
    return {"products": product_list}
# END
