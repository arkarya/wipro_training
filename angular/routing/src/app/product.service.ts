import { Injectable } from '@angular/core';
import { Product } from './product';
@Injectable({
  providedIn: 'root',
})
export class ProductService {
  products: Product[] = [
    { id: 1, name: 'Laptop', price: 45000 },
    { id: 2, name: 'Mouse', price: 700 },
    { id: 3, name: 'Keyboard', price: 900 },
    { id: 4, name: 'Pendrive', price: 678 },
    { id: 5, name: 'Mobile', price: 21999 },
    { id: 6, name: 'Charger', price: 500 },
    { id: 7, name: 'Socket', price: 50 },
    { id: 8, name: 'SSD', price: 5000 },
    { id: 9, name: 'HDD', price: 3000 },
    { id: 10, name: 'RAM', price: 4500 },
  ];
  getProducts() {
    return this.products;
  }

  getProductById(id: number) {
    return this.products.find((p) => p.id === id);
  }

  saveProduct(product: Product) {
    this.products.push({ ...product });
  }
}
