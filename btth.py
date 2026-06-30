from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class CreateProduct(BaseModel):
    id: int
    name: str
    price: float

products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]

@app.post('/products')
def add_product(new_product: CreateProduct):
    if not new_product.name:
        return {
            'detail': 'Product name can not be left blank'
        }
    if new_product.price <= 0:
        return {
            'detail': 'Product price must be higher than 0'
        }
    products.append({
        'id': new_product.id,
        'name': new_product.name,
        'price': new_product.price
    })
    return {
        'detail': 'Add new product successful',
        'data': {
            'id': new_product.id,
            'name': new_product.name,
            'price': new_product.price
        }
    }

@app.get('/products')
def show_all():
    return {
        'detail': 'Product list',
        'data': products
    }

@app.delete('/products/{product_id}')
def delete_product(product_id: int):
    for i, pro in enumerate(products):
        if pro['id'] == product_id:
            products.pop(i)
            return {
                'detail': 'Delete successful',
                'data': pro
            }
    return {
        "detail": "Product not found"
    }