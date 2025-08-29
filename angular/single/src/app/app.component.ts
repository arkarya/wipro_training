import { Component } from '@angular/core';
import { Product } from './products';

@Component({
  selector: 'app-root',
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.css'],
})
export class AppComponent {
  title = 'single';
  products: Product[] = [
    { id: 1, name: 'Pens', price: 5 },
    { id: 2, name: 'Pencil', price: 4 },
    { id: 3, name: 'Pencil Box', price: 50 },
    { id: 4, name: 'Bottle', price: 500 },
    { id: 5, name: 'Eraser', price: 3 },
    { id: 6, name: 'Sharpener', price: 2 },
  ];
  newProduct: Product[] = [];

  selectedProduct(product: Product) {
    this.newProduct.push(product);
  }
}
